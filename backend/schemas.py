from pydantic import BaseModel, Field, HttpUrl
from typing import Optional, List, Dict, Any
from uuid import UUID
from datetime import datetime
from enum import Enum
import json

class LeadStatusEnum(str, Enum):
    DISCOVERED = "DISCOVERED"
    ENRICHING = "ENRICHING"
    ENRICHED = "ENRICHED"
    IN_CADENCE = "IN_CADENCE"
    MEETING_SCHEDULED = "MEETING_SCHEDULED"
    CLOSED = "CLOSED"

class LeadBase(BaseModel):
    google_place_id: Optional[str] = None
    name: str
    category: Optional[str] = None
    address: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    website_url: Optional[str] = None
    phone: Optional[str] = None
    google_rating: Optional[float] = None
    google_reviews_count: int = 0
    status: LeadStatusEnum = LeadStatusEnum.DISCOVERED

class LeadCreate(LeadBase):
    pass

class LeadResponse(LeadBase):
    id: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class LeadEnrichmentBase(BaseModel):
    cnpj: Optional[str] = None
    company_legal_name: Optional[str] = None
    qsa_partners: Optional[Dict[str, Any]] = None
    has_mobile_app: bool = False
    has_client_portal: bool = False
    has_ssl: bool = False
    mobile_speed_score: Optional[int] = None
    seo_score: Optional[int] = None
    is_responsive: bool = True
    has_pixels: bool = False
    tech_gap_score: int = 0
    social_links: Optional[Dict[str, Any]] = None

class LeadEnrichmentResponse(LeadEnrichmentBase):
    id: UUID
    lead_id: UUID
    enriched_at: datetime

    class Config:
        from_attributes = True

class ProspectSearchRequest(BaseModel):
    query: str
    location: str
    radius_km: int = Field(default=5, ge=1, le=50)

class OutreachRequest(BaseModel):
    lead_id: UUID
    channel: str = "WHATSAPP"
    template_id: str
    personalized_message: str

class OutreachResponse(BaseModel):
    id: UUID
    lead_id: UUID
    status: str
    sent_at: datetime

    class Config:
        from_attributes = True
