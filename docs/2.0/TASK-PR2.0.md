# TASK-PR 2.0 — LeadMap Pro (Detalhamento Granular de Ações & Checklists por Agente)

## Visão Geral do Pipeline de QA
Este documento detalha o roteamento atômico das ações para cada desenvolvedor (**@carol** no Frontend, **@rj** no Backend e **@daryl** na Infra). Cada acão possui uma lista com caixa de seleção (`- [ ]`) para acompanhamento em tempo real durante as revisões dos Quality Gates da **Judith**.

---

## ⚙️ Trilha Backend & Banco de Dados (@rj)

### `TASK-BE-01`: Setup de Schema Prisma & Migration Base
- **Atribuído a**: `@rj`
- **Especificação**: Implementar a modelagem relacional conforme [`docs/2.0/SDD-SPEC2.0.md`](file:///home/rai-moratto/Documents/projetos/software-house/software-house/projects/leadmap-pro/docs/2.0/SDD-SPEC2.0.md).
- **Checklist de Ações**:
  - [x] Criar/atualizar o arquivo `prisma/schema.prisma` com o enum `LeadStatus` (`DISCOVERED`, `ENRICHING`, `ENRICHED`, `IN_CADENCE`, `MEETING_SCHEDULED`, `CLOSED`).
  - [x] Mapear o model `Lead` com nomes de colunas estritamente em `snake_case` (`google_place_id`, `website_url`, `google_rating`, `google_reviews_count`).
  - [x] Mapear o model `LeadEnrichment` com chave estrangeira `lead_id` em cascata.
  - [x] Mapear o model `LeadOutreachLog` com o histórico de mensagens enviadas.
  - [x] Executar `npx prisma migrate dev --name init_leadmap_2.0` e verificar criação limpa de tabelas.

### `TASK-BE-02`: API de Busca Google Maps Live Engine (`POST /api/v1/prospects/search`)
- **Atribuído a**: `@rj`
- **Especificação**: Conectar a rota de busca à API do Google Places / Scraper em tempo real.
- **Checklist de Ações**:
  - [x] Criar o endpoint `POST /api/v1/prospects/search` em `src/app/api/v1/prospects/search/route.ts`.
  - [x] Validar o payload de entrada via schema Zod (`query`, `location`, `radius_km`).
  - [x] Executar a busca de estabelecimentos no Google Places API / Live Scraper.
  - [x] Salvar/atualizar estabelecimentos na tabela `leads` com status `DISCOVERED` sem duplicar por `google_place_id`.
  - [x] Retornar o JSON padronizado com latência `< 3000ms`.

### `TASK-BE-03`: Worker Assíncrono (BullMQ + Playwright + BeautifulSoup) & Tech Gap
- **Atribuído a**: `@rj`
- **Especificação**: Criar a esteira de background em BullMQ para raspagem profunda e cálculo do Tech Gap Score.
- **Checklist de Ações**:
  - [x] Configurar a fila BullMQ `enrichment-queue` conectada ao Redis.
  - [x] Implementar a rota `POST /api/v1/prospects/enrich` para enfileirar o `lead_id`.
  - [x] Criar o worker Playwright + BeautifulSoup para consultar dados cadastrais de CNPJ e Quadro de Sócios (QSA).
  - [x] Executar varredura na URL do website para auditar App Mobile, SSL, Responsividade, SEO Score e Pixels.
  - [x] Calcular o `tech_gap_score` (0-100) e gravar na tabela `lead_enrichments`.
  - [x] Atualizar a tabela `leads` para o status `ENRICHED`.

### `TASK-BE-04`: Sincronização Supabase CRM & Integration Evolution API (WhatsApp)
- **Atribuído a**: `@rj`
- **Especificação**: Integração com a base central do Supabase CRM e serviço de envio de WhatsApp.
- **Checklist de Ações**:
  - [x] Criar a service de envio de Webhook em tempo real enviando o payload enriquecido ao Supabase CRM.
  - [x] Criar o endpoint `POST /api/v1/outreach/whatsapp`.
  - [x] Formatar o template de mensagem substituindo as tags variáveis (`{{empresa_nome}}`, `{{nome_socio}}`, `{{tech_score}}`, `{{tech_gap_resumo}}`, `{{site_url}}`, `{{site_rating}}`, `{{site_reviews}}`, `{{site_phone}}`, `{{site_email}}`, `{{site_address}}`, `{{site_social_links}}`).
  - [x] Realizar a chamada de envio na Evolution API.
  - [x] Gravar a ocorrência de envio na tabela `lead_outreach_logs`.

---

## 🎨 Trilha Frontend (@carol)

### `TASK-FE-01`: Interface de Busca com Mapa Interativo & Drawer Lateral
- **Atribuído a**: `@carol`
- **Especificação**: Implementar a visualização da busca de empresas conforme o `docs/design.md`.
- **Checklist de Ações**:
  - [] Construir a barra de busca proeminente com campos de palavra-chave, cidade e raio.
  - [] Integrar o mapa Leaflet/Google Maps renderizando os marcadores com dados dinâmicos da API `POST /api/v1/prospects/search`.
  - [] Desenvolver a gaveta lateral (Prospecting Drawer) exibindo dados brutos (Nome, Rating, Telefone, Site, Endereço).
  - [] Adicionar botão "Enriquecer com Playwright" acionando a rota `POST /api/v1/prospects/enrich`.

### `TASK-FE-02`: Mini CRM Nativo (Kanban Drag-and-Drop) & Modal WhatsApp
- **Atribuído a**: `@carol`
- **Especificação**: Montar a gestão de funil em Kanban e a modal de disparo de mensagens.
- **Checklist de Ações**:
  - [] Implementar o quadro Kanban com as 5 colunas (*Descoberto*, *Enriquecido*, *Em Cadência*, *Reunião Agendada*, *Fechado*).
  - [] Adicionar a funcionalidade drag-and-drop atualizando o status do lead na API.
  - [] Criar a modal "Abordar via WhatsApp" permitindo visualizar e editar as variáveis do template de mensagem antes do envio.
  - [] Conectar a modal ao endpoint `POST /api/v1/outreach/whatsapp` exibindo toast de confirmação.

---

## 🛡️ Quality Gate & Validação da Judith

| Dimensão | Peso | Critério Binário de Aprovação |
| :--- | :--- | :--- |
| **1. Schemas & SDD-SPEC (`SDD-SPEC2.0.md`)** | **35%** | 100% de nomes de colunas e enums em `snake_case` no Prisma e payloads OpenAPI exatos. |
| **2. Pipeline Linear de Dados** | **35%** | Conclusão sem erros da cadeia: Busca ➔ Scraping ➔ Sync Supabase ➔ Outreach. |
| **3. Cobertura BDD (`ACCEPTANCE-CRITERIA2.0.md`)** | **30%** | Testes automatizados executados via Vitest/Jest cobrindo os cenários Gherkin com cobertura `>= 85%`. |
