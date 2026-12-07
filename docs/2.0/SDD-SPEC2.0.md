# SDD-SPEC 2.0 — Software Design Document & SSoT Técnica (LeadMap Pro)

## 1. Visão Geral da Arquitetura de Dados
O **LeadMap Pro 2.0** adota um schema relacional simples em **snake_case** rodando no PostgreSQL (Supabase).

```mermaid
erDiagram
    leads ||--o| lead_enrichments : "possui"
    leads ||--o{ lead_outreach_logs : "registra"
    
    leads {
        uuid id PK
        string google_place_id UK
        string name
        string category
        string address
        decimal latitude
        decimal longitude
        string website_url
        string phone
        decimal google_rating
        int google_reviews_count
        string status
        timestamp created_at
        timestamp updated_at
    }

    lead_enrichments {
        uuid id PK
        uuid lead_id FK
        string cnpj
        string company_legal_name
        jsonb qsa_partners
        boolean has_mobile_app
        boolean has_client_portal
        boolean has_ssl
        int mobile_speed_score
        int seo_score
        boolean is_responsive
        boolean has_pixels
        int tech_gap_score
        jsonb social_links
        timestamp enriched_at
    }

    lead_outreach_logs {
        uuid id PK
        uuid lead_id FK
        string channel
        string template_used
        text message_content
        string status
        timestamp sent_at
    }
```

---

## 2. Prisma Database Schema (`prisma/schema.prisma`)

```prisma
datasource db {
  provider = "postgresql"
  url      = env("DATABASE_URL")
}

generator client {
  provider = "prisma-client-js"
}

enum LeadStatus {
  DISCOVERED
  ENRICHING
  ENRICHED
  IN_CADENCE
  MEETING_SCHEDULED
  CLOSED
}

model Lead {
  id                 String             @id @default(uuid()) @db.Uuid
  googlePlaceId      String?            @unique @map("google_place_id")
  name               String
  category           String?
  address            String?
  latitude           Decimal?           @db.Decimal(10, 7)
  longitude          Decimal?           @db.Decimal(10, 7)
  websiteUrl         String?            @map("website_url")
  phone              String?
  googleRating       Decimal?           @map("google_rating") @db.Decimal(3, 2)
  googleReviewsCount Int?               @default(0) @map("google_reviews_count")
  status             LeadStatus         @default(DISCOVERED)
  createdAt          DateTime           @default(now()) @map("created_at")
  updatedAt          DateTime           @updatedAt @map("updated_at")
  
  enrichment         LeadEnrichment?
  outreachLogs       LeadOutreachLog[]

  @@map("leads")
}

model LeadEnrichment {
  id                String   @id @default(uuid()) @db.Uuid
  leadId            String   @unique @map("lead_id") @db.Uuid
  cnpj              String?
  companyLegalName  String?  @map("company_legal_name")
  qsaPartners       Json?    @map("qsa_partners")
  hasMobileApp      Boolean  @default(false) @map("has_mobile_app")
  hasClientPortal   Boolean  @default(false) @map("has_client_portal")
  hasSsl            Boolean  @default(false) @map("has_ssl")
  mobileSpeedScore  Int?     @map("mobile_speed_score")
  seoScore          Int?     @map("seo_score")
  isResponsive      Boolean  @default(true) @map("is_responsive")
  hasPixels         Boolean  @default(false) @map("has_pixels")
  techGapScore      Int      @default(0) @map("tech_gap_score")
  socialLinks       Json?    @map("social_links")
  enrichedAt        DateTime @default(now()) @map("enriched_at")

  lead              Lead     @relation(fields: [leadId], references: [id], onDelete: Cascade)

  @@map("lead_enrichments")
}

model LeadOutreachLog {
  id             String   @id @default(uuid()) @db.Uuid
  leadId         String   @map("lead_id") @db.Uuid
  channel        String   @default("WHATSAPP")
  templateUsed   String?  @map("template_used")
  messageContent String   @map("message_content")
  status         String   @default("SENT")
  sentAt         DateTime @default(now()) @map("sent_at")

  lead           Lead     @relation(fields: [leadId], references: [id], onDelete: Cascade)

  @@map("lead_outreach_logs")
}
```

---

## 3. Contratos de API REST (Endpoints Single-User)

### `POST /api/v1/prospects/search`
- **Descrição**: Executa a busca no Google Maps e salva os novos estabelecimentos na tabela `leads`.
- **Payload Request**:
```json
{
  "query": "Distribuidora",
  "location": "São Paulo, SP",
  "radius_km": 5
}
```
- **Payload Response (200 OK)**:
```json
{
  "total": 12,
  "leads": [
    {
      "id": "c39e4a8b-1234-4567-89ab-cdef01234567",
      "google_place_id": "ChIJN1t_tDeuEmsRUsoyG83frY4",
      "name": "Distribuidora Silva & Cia",
      "category": "Distribuidora de Alimentos",
      "address": "Av. Paulista, 1000 - Bela Vista, SP",
      "website_url": "https://distribuidorasilva.com.br",
      "phone": "+5511999998888",
      "google_rating": 4.5,
      "google_reviews_count": 38,
      "status": "DISCOVERED"
    }
  ]
}
```

---

### `POST /api/v1/prospects/enrich`
- **Descrição**: Enfileira o lead no BullMQ para execução do Playwright + BeautifulSoup.
- **Payload Request**:
```json
{
  "lead_id": "c39e4a8b-1234-4567-89ab-cdef01234567"
}
```
- **Payload Response (202 Accepted)**:
```json
{
  "job_id": "job_99812",
  "status": "ENRICHING_QUEUED"
}
```

---

### `POST /api/v1/outreach/whatsapp`
- **Descrição**: Substitui as variáveis dinâmicas e dispara a mensagem via Evolution API.
- **Payload Request**:
```json
{
  "lead_id": "c39e4a8b-1234-4567-89ab-cdef01234567",
  "phone": "+5511999998888",
  "message_template": "Olá {{nome_socio}}, vi que a {{empresa_nome}} possui nota {{site_rating}} no Google Maps ({{site_reviews}} avaliações). Notamos que seu site {{site_url}} não possui App Mobile e tem déficit de SEO/Responsividade (Score {{tech_score}}). Gostaria de agendar uma reunião rápida?"
}
```
- **Payload Response (200 OK)**:
```json
{
  "success": true,
  "evolution_api_id": "msg_9812739812",
  "status": "SENT"
}
```
