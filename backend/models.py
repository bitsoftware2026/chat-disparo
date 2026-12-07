import enum
from sqlalchemy import Column, String, Numeric, Integer, Boolean, DateTime, Enum, ForeignKey
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid

from .database import Base

class LeadStatusEnum(str, enum.Enum):
    DISCOVERED = "DISCOVERED"
    ENRICHING = "ENRICHING"
    ENRICHED = "ENRICHED"
    IN_CADENCE = "IN_CADENCE"
    MEETING_SCHEDULED = "MEETING_SCHEDULED"
    CLOSED = "CLOSED"

class Lead(Base):
    __tablename__ = "leads"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    google_place_id = Column(String, unique=True, nullable=True)
    name = Column(String, nullable=False)
    category = Column(String, nullable=True)
    address = Column(String, nullable=True)
    latitude = Column(Numeric(10, 7), nullable=True)
    longitude = Column(Numeric(10, 7), nullable=True)
    website_url = Column(String, nullable=True)
    phone = Column(String, nullable=True)
    google_rating = Column(Numeric(3, 2), nullable=True)
    google_reviews_count = Column(Integer, default=0)
    status = Column(Enum(LeadStatusEnum, native_enum=False, length=50), default=LeadStatusEnum.DISCOVERED)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    enrichment = relationship("LeadEnrichment", back_populates="lead", uselist=False, cascade="all, delete-orphan")
    outreach_logs = relationship("LeadOutreachLog", back_populates="lead", cascade="all, delete-orphan")

class LeadEnrichment(Base):
    __tablename__ = "lead_enrichments"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    lead_id = Column(UUID(as_uuid=True), ForeignKey("leads.id", ondelete="CASCADE"), unique=True, nullable=False)
    cnpj = Column(String, nullable=True)
    company_legal_name = Column(String, nullable=True)
    qsa_partners = Column(JSONB, nullable=True)
    has_mobile_app = Column(Boolean, default=False)
    has_client_portal = Column(Boolean, default=False)
    has_ssl = Column(Boolean, default=False)
    mobile_speed_score = Column(Integer, nullable=True)
    seo_score = Column(Integer, nullable=True)
    is_responsive = Column(Boolean, default=True)
    has_pixels = Column(Boolean, default=False)
    tech_gap_score = Column(Integer, default=0)
    social_links = Column(JSONB, nullable=True)
    enriched_at = Column(DateTime(timezone=True), server_default=func.now())

    lead = relationship("Lead", back_populates="enrichment")

class LeadOutreachLog(Base):
    __tablename__ = "lead_outreach_logs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    lead_id = Column(UUID(as_uuid=True), ForeignKey("leads.id", ondelete="CASCADE"), nullable=False)
    channel = Column(String, default="WHATSAPP")
    template_used = Column(String, nullable=True)
    message_content = Column(String, nullable=False)
    status = Column(String, default="SENT")
    sent_at = Column(DateTime(timezone=True), server_default=func.now())

    lead = relationship("Lead", back_populates="outreach_logs")
