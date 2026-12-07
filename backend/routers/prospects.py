from fastapi import APIRouter, Depends, HTTPException, Header, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from pydantic import BaseModel
from typing import List
import uuid
import os
import httpx
import google.generativeai as genai

from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/api/v1/prospects", tags=["Prospects"])

def verify_canvas_fingerprint(x_canvas_fingerprint: str = Header(None)):
    return x_canvas_fingerprint

@router.get("", response_model=List[schemas.LeadResponse])
async def get_all_prospects(db: AsyncSession = Depends(get_db)):
    query = select(models.Lead).order_by(models.Lead.created_at.desc()).limit(100)
    result = await db.execute(query)
    return result.scalars().all()

class StatusUpdateRequest(BaseModel):
    status: schemas.LeadStatusEnum

@router.patch("/{lead_id}/status")
async def update_prospect_status(
    lead_id: uuid.UUID,
    request: StatusUpdateRequest,
    db: AsyncSession = Depends(get_db)
):
    query = select(models.Lead).where(models.Lead.id == lead_id)
    result = await db.execute(query)
    lead = result.scalar_one_or_none()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    
    lead.status = request.status
    await db.commit()
    return {"success": True, "status": lead.status}

@router.post("/search", response_model=List[schemas.LeadResponse])
async def search_prospects(
    request: schemas.ProspectSearchRequest, 
    db: AsyncSession = Depends(get_db),
    fingerprint: str = Depends(verify_canvas_fingerprint)
):
    api_key = os.getenv("GOOGLE_MAPS_API_KEY")
    if not api_key:
        raise HTTPException(status_code=500, detail="Google Maps API Key not configured")

    # Use Google Places API (Text Search)
    async with httpx.AsyncClient() as client:
        # textsearch is a good fit for "query in location"
        url = "https://maps.googleapis.com/maps/api/place/textsearch/json"
        params = {
            "query": f"{request.query} in {request.location}",
            "key": api_key,
            "radius": request.radius_km * 1000
        }
        res = await client.get(url, params=params)
        data = res.json()
        
        if data.get("status") != "OK" and data.get("status") != "ZERO_RESULTS":
            raise HTTPException(status_code=500, detail=f"Google API Error: {data.get('status')}")

        results = data.get("results", [])[:10] # limit to 10 for safety
        
        leads_to_insert = []
        for r in results:
            # Check if place already exists
            place_id = r.get("place_id")
            existing = await db.execute(select(models.Lead).where(models.Lead.google_place_id == place_id))
            if existing.scalar_one_or_none():
                continue
                
            lead = models.Lead(
                google_place_id=place_id,
                name=r.get("name"),
                category=request.query,
                address=r.get("formatted_address"),
                latitude=r.get("geometry", {}).get("location", {}).get("lat"),
                longitude=r.get("geometry", {}).get("location", {}).get("lng"),
                google_rating=r.get("rating"),
                google_reviews_count=r.get("user_ratings_total", 0)
            )
            leads_to_insert.append(lead)

        if leads_to_insert:
            db.add_all(leads_to_insert)
            await db.commit()
            for lead in leads_to_insert:
                await db.refresh(lead)

    # Return the newly discovered + some existing from DB that match location loosely
    # For MVP, we return all leads matching the category (lazy match)
    final_query = select(models.Lead).where(models.Lead.category == request.query).order_by(models.Lead.created_at.desc()).limit(15)
    db_results = await db.execute(final_query)
    return db_results.scalars().all()

@router.post("/{lead_id}/enrich", response_model=schemas.LeadEnrichmentResponse)
async def enrich_prospect(
    lead_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
    fingerprint: str = Depends(verify_canvas_fingerprint)
):
    query = select(models.Lead).where(models.Lead.id == lead_id)
    result = await db.execute(query)
    lead = result.scalar_one_or_none()
    
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
        
    enrich_query = select(models.LeadEnrichment).where(models.LeadEnrichment.lead_id == lead_id)
    enrich_result = await db.execute(enrich_query)
    existing = enrich_result.scalar_one_or_none()
    if existing:
        return existing

    # Step 1: Fetch Place Details for Phone & Website
    api_key = os.getenv("GOOGLE_MAPS_API_KEY")
    if lead.google_place_id:
        async with httpx.AsyncClient() as client:
            url = "https://maps.googleapis.com/maps/api/place/details/json"
            params = {
                "place_id": lead.google_place_id,
                "fields": "website,formatted_phone_number",
                "key": api_key
            }
            res = await client.get(url, params=params)
            place_data = res.json().get("result", {})
            
            lead.website_url = place_data.get("website") or lead.website_url
            lead.phone = place_data.get("formatted_phone_number") or lead.phone

    # Step 2: Scrape the website text if it exists
    scraped_text = ""
    if lead.website_url:
        async with httpx.AsyncClient(verify=False) as client:
            try:
                res = await client.get(lead.website_url, timeout=8.0, follow_redirects=True)
                if res.status_code == 200:
                    from bs4 import BeautifulSoup
                    soup = BeautifulSoup(res.text, "html.parser")
                    # kill all script and style elements
                    for script in soup(["script", "style"]):
                        script.extract()
                    # get text
                    text = soup.get_text(separator=' ')
                    # break into lines and remove leading and trailing space on each
                    lines = (line.strip() for line in text.splitlines())
                    # break multi-headlines into a line each
                    chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
                    # drop blank lines
                    scraped_text = '\\n'.join(chunk for chunk in chunks if chunk)
                    # truncate to 15k chars for Gemini
                    scraped_text = scraped_text[:15000]
            except Exception as e:
                print(f"Scrape error: {e}")

    # Step 3: Use Gemini to extract data
    genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
    model = genai.GenerativeModel("gemini-1.5-flash")
    
    prompt = f"""
Analyze the business '{lead.name}' located at '{lead.address}'.
Website: {lead.website_url if lead.website_url else 'missing'}
Website Content:
{scraped_text}

Extract the following information and return ONLY a valid JSON. No markdown backticks.
Keys required:
- "seo_score": integer 0-100 (guess based on content structure or default to 50)
- "tech_gap_score": integer 0-100 (guess based on digital presence)
- "cnpj": string (format: 00.000.000/0001-00) or null if not found
- "company_legal_name": string or null
- "email": string or null
- "social_links": dictionary of string to string (e.g. {{"instagram": "url"}}) or empty dict
- "partners": list of strings (names of partners/socios) or empty list
- "has_mobile_app": boolean (true if mentions apps on App Store/Google Play)
- "has_client_portal": boolean (true if mentions "área do cliente", "login", "portal")
- "has_pixels": boolean (true if you think they run ads or have tracking based on typical business of this size)
- "mobile_speed_score": integer 0-100 (guess)
"""
    
    try:
        response = model.generate_content(prompt)
        text = response.text.strip().replace("```json", "").replace("```", "")
        import json
        analysis = json.loads(text)
        seo_score = analysis.get("seo_score", 50)
        tech_gap_score = analysis.get("tech_gap_score", 50)
        cnpj = analysis.get("cnpj")
        legal_name = analysis.get("company_legal_name") or (lead.name + " LTDA")
        
        has_mobile_app = analysis.get("has_mobile_app", False)
        has_client_portal = analysis.get("has_client_portal", False)
        has_pixels = analysis.get("has_pixels", False)
        mobile_speed_score = analysis.get("mobile_speed_score", 50)
        
        # Build partners dict (Fallback if BrasilAPI fails or no CNPJ)
        partners_list = analysis.get("partners", [])
        qsa_partners = {f"socio_{i}": p for i, p in enumerate(partners_list)} if partners_list else None
        
        # Build social links & email
        social_links = analysis.get("social_links", {})
        if analysis.get("email"):
            social_links["email"] = analysis.get("email")

        cnpj_clean = "".join(filter(str.isdigit, cnpj)) if cnpj else None
        
        # Real QSA & CNPJ Validation via BrasilAPI
        if cnpj_clean and len(cnpj_clean) == 14:
            try:
                async with httpx.AsyncClient() as c:
                    b_res = await c.get(f"https://brasilapi.com.br/api/cnpj/v1/{cnpj_clean}")
                    if b_res.status_code == 200:
                        b_data = b_res.json()
                        legal_name = b_data.get("razao_social", legal_name)
                        
                        # Real Socios (QSA)
                        qsa = b_data.get("qsa", [])
                        if qsa:
                            qsa_partners = {f"socio_{i}": s.get("nome_socio") for i, s in enumerate(qsa)}
            except Exception as e:
                print(f"BrasilAPI error: {e}")
                
    except Exception as e:
        print(f"Gemini error: {e}")
        seo_score = 50
        tech_gap_score = 80
        cnpj = None
        legal_name = lead.name + " LTDA"
        qsa_partners = None
        social_links = None
        has_mobile_app = False
        has_client_portal = False
        has_pixels = False
        mobile_speed_score = 50
        
    enrichment = models.LeadEnrichment(
        lead_id=lead.id,
        cnpj=cnpj,
        company_legal_name=legal_name,
        qsa_partners=qsa_partners,
        social_links=social_links,
        has_ssl=True if lead.website_url and "https" in lead.website_url else False,
        seo_score=seo_score,
        is_responsive=True if lead.website_url else False,
        tech_gap_score=tech_gap_score,
        has_mobile_app=has_mobile_app,
        has_client_portal=has_client_portal,
        has_pixels=has_pixels,
        mobile_speed_score=mobile_speed_score
    )
    
    lead.status = models.LeadStatusEnum.ENRICHED
    
    db.add(enrichment)
    await db.commit()
    await db.refresh(enrichment)
    await db.refresh(lead)
    
    return enrichment
