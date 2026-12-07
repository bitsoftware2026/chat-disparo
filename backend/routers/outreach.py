from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
import httpx
import os

from ..database import get_db
from .. import models, schemas
from .prospects import verify_canvas_fingerprint

router = APIRouter(prefix="/api/v1/outreach", tags=["Outreach"])

@router.post("/whatsapp", response_model=schemas.OutreachResponse)
async def send_whatsapp_outreach(
    request: schemas.OutreachRequest,
    db: AsyncSession = Depends(get_db),
    fingerprint: str = Depends(verify_canvas_fingerprint)
):
    query = select(models.Lead).where(models.Lead.id == request.lead_id)
    result = await db.execute(query)
    lead = result.scalar_one_or_none()
    
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
        
    waha_url = os.getenv("WAHA_API_URL", "http://localhost:3050")
    waha_session = os.getenv("WAHA_SESSION", "leadmap")
    
    # We need a valid phone format for WhatsApp. e.g. 5511999999999@c.us
    if not lead.phone:
        raise HTTPException(status_code=400, detail="Lead has no phone number")
        
    # Clean phone: keep only numbers
    clean_phone = "".join(filter(str.isdigit, lead.phone))
    # Prepend 55 if length is 10 or 11 (Brazilian numbers) and missing country code
    if len(clean_phone) in [10, 11] and not clean_phone.startswith("55"):
        clean_phone = "55" + clean_phone
        
    chat_id = f"{clean_phone}@c.us"
    
    # Actually call WAHA API to send message
    async with httpx.AsyncClient() as client:
        try:
            res = await client.post(
                f"{waha_url}/api/sendText",
                json={
                    "session": waha_session,
                    "chatId": chat_id,
                    "text": request.personalized_message
                },
                timeout=10.0
            )
            if res.status_code not in (200, 201):
                print(f"WAHA error: {res.text}")
                # We still log it but maybe status is FAILED
                status = "FAILED"
            else:
                status = "SENT"
        except Exception as e:
            print(f"Error calling WAHA: {e}")
            status = "FAILED"
        
    log = models.LeadOutreachLog(
        lead_id=lead.id,
        channel=request.channel,
        template_used=request.template_id,
        message_content=request.personalized_message,
        status=status
    )
    
    db.add(log)
    
    if status == "SENT":
        lead.status = models.LeadStatusEnum.IN_CADENCE
    
    await db.commit()
    await db.refresh(log)
    
    return log
