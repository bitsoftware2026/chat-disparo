# ADR 2.0 — Architectural Decision Records (LeadMap Pro)

## 🎯 Contexto e Premissa de Arquitetura Single-User (Software Pessoal)
Como o **LeadMap Pro 2.0** é um software pessoal de uso exclusivo da Software House, **eliminamos complexidades desnecessárias**:
- ❌ Sem Auth JWT com Multi-tenant / Organizações / Permissões de Roles.
- ❌ Sem validações de senha rigorosas, suporte a múltiplos usuários ou billing.
- ✅ **Foco 100% no Pipeline Linear de Ingestão e Processamento Assíncrono**: `Busca Google Maps` ➔ `Fila de Scraping (BullMQ)` ➔ `Banco PostgreSQL (Supabase)` ➔ `Sync Supabase CRM` ➔ `Outreach WhatsApp (Evolution API)`.

---

## 📌 ADR-001: Monólito Enxuto (Next.js App Router + Supabase + BullMQ/Redis)

- **Status**: `ACEITO`
- **Decisão**: 
  - Usar **Next.js 14+ (App Router)** unificando o Frontend minimalista e os API Routes de backend em um único projeto python fastapi.
  - Usar **Zod** conectado diretamente ao **PostgreSQL / Supabase** da Software House com schemas em `snake_case`.
  - Usar **BullMQ + Redis** para fila de background jobs (Deep Scraping com Playwright + BeautifulSoup) sem travar a interface visual.
- **Justificativa**: Garante execução ultra-rápida em um único repositório, mantendo a performance da esteira assíncrona.

---

## 📌 ADR-002: Pipeline de Dados Linear & Auto-Sync Supabase CRM

- **Status**: `ACEITO`
- **Decisão**: 
  - Toda busca do Google Maps salva o lead inicialmente no status `DISCOVERED` na tabela `leads`.
  - O enfileiramento no BullMQ envia o `lead_id` para o worker de Playwright + BeautifulSoup. O worker atualiza a tabela `leads` para `ENRICHED` e grava a pontuação `tech_gap_score` e a tabela relacionada `lead_enrichments`.
  - Um trigger de aplicação dispara o webhook/client diretamente para a base principal do **Supabase CRM** com o payload completo enriquecido.
- **Justificativa**: Mantém o ciclo de dados previsível, simples e sem acoplamento.

---

## 📌 ADR-003: Integration Engine — Disparador Evolution API (WhatsApp)

- **Status**: `ACEITO`
- **Decisão**: 
  - Integração direta HTTP via `fetch` / `axios` com a **Evolution API** local/remota.
  - Templates de mensagem pré-configurados com substituição dinâmica de tags (`{{empresa_nome}}`, `{{nome_socio}}`, `{{tech_score}}`, `{{tech_gap_resumo}}`, `{{site_url}}`, `{{site_rating}}`, `{{site_reviews}}`, `{{site_phone}}`, `{{site_email}}`, `{{site_address}}`, `{{site_social_links}}`).
  - Gravação do histórico na tabela `lead_outreach_logs`.
- **Justificativa**: Implementação direta de 1 clique no frontend ou via gatilho no Kanban sem complexidade de microserviços.
