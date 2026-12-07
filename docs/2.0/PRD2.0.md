# PRD 2.0 — LeadMap Pro (Product Requirements Document)

## 1. Visão de Produto & Escopo Geral
O **LeadMap Pro 2.0** é a ferramenta proprietária de **Prospecção Ativa B2B, Enriquecimento Tecnográfico e Qualificação de Leads** da Software House. O sistema automatiza todo o processo de prospecção comercial: desde a busca de empresas no Google Maps até a auditoria com Playwright + BeautifulSoup, a sincronização instantânea com o Supabase CRM e o disparo de cadências via WhatsApp (Evolution API).

---

## 2. Personas Internas & Papéis Operacionais

| Persona | Papel Operacional | Objetivos Principais | Necessidade de Produto |
| :--- | :--- | :--- | :--- |
| **SDR / Prospector Interno** | Encontrar e qualificar empresas da região/nicho diariamente | Descobrir sócios, WhatsApp de decisores e enviar abordagem | Busca no Google Maps, scraping automático de CNPJ/Sócios e dispor gatilho WhatsApp |
| **Account Executive (AE)** | Agendar e fechar reuniões de desenvolvimento de software | Entrar na reunião sabendo o déficit tecnológico real do cliente | Ficha completa do lead com relatório de Tech Gap, SEO e Responsividade |
| **Tech Lead / CEO** | Visibilidade do funil e previsibilidade de novos projetos | Acompanhar a conversão de leads e gerenciar os dados centralizados | Integração total em tempo real com o Supabase CRM da Software House |

---

## 3. Arquitetura de Módulos & Funcionalidades Detalhadas

### Módulo 1: Live Google Maps Prospecting Engine
- **Search Live API / Scraper**:
  - Busca por palavra-chave, categoria comercial, cidade e raio (km) com visualização interativa no mapa.
  - Exibição de cards de negócios com status instantâneo (Website, Rating Google, Telefone Comercial).
  - Ingestão em lote ou individual para a fila de enriquecimento.

### Módulo 2: Deep Web Scraping (Playwright + BeautifulSoup) & Tech Gap Engine
- **Enriquecimento Cadastral & Societário**:
  - Busca automática de CNPJ e dados com nome dos sócios, contatos, redes sociais e e-mail.
- **Tech Stack, SEO & Digital Footprint Inspection**:
  - Crawler com Playwright + BeautifulSoup para verificar presença de App Mobile (Play Store / App Store), Portal de Clientes, SSL, SEO, Responsividade e tags de rastreamento (GTM/Pixels).
- **Tech Gap Score (0 a 100)**:
  - Pontuação automatizada calculando a oportunidade de venda de software.

### Módulo 3: Mini CRM Nativo & Sync Supabase CRM Engine
- **Mini CRM Nativo com Funil**:
  - Visualização dos leads descobertos, enriquecidos e em prospeção.
- **Sincronização Supabase CRM**:
  - Sincronização automática via Webhooks em tempo real com o Supabase CRM interno da Software House com o payload completo enriquecido.

### Módulo 4: Active Outreach Engine (Automação WhatsApp)
- **Sequências Multicanal (WhatsApp - Evolution API)**:
  - Disparo de mensagens personalizadas via Evolution API enriquecidas com o diagnóstico técnico do lead.
  - Variáveis no template: `{{empresa_nome}}`, `{{nome_socio}}`, `{{tech_score}}`, `{{tech_gap_resumo}}`, `{{site_url}}`, `{{site_rating}}`, `{{site_reviews}}`, `{{site_phone}}`, `{{site_email}}`, `{{site_address}}`, `{{site_social_links}}`.
- **Log Cronológico com Sync Supabase**:
  - Histórico unificado de contatos e status de resposta com sincronização direta no Supabase.

---

## 4. Matriz MoSCoW (Versão 2.0 Interna)

| Categoria | Funcionalidade | Justificativa |
| :--- | :--- | :--- |
| **Must Have (Obrigatório 2.0)** | - Busca no Google Maps em tempo real<br>- Deep Scraping com Playwright + BeautifulSoup (CNPJ, QSA, Sócios)<br>- Diagnosticador de Tech Gap (App Mobile, SEO, SSL, Responsividade)<br>- Mini CRM Nativo + Sync em tempo real com Supabase CRM<br>- Disparo de WhatsApp personalizado via Evolution API com payload enriquecido | Conjunto de funcionalidades essenciais para o fluxo interno da Software House. |
| **Should Have (Desejável)** | - Histórico detalhado de logs de entrega do WhatsApp<br>- Exportação em PDF do relatório diagnótico para apresentar na reunião | Facilita a abordagem do AE durante a reunião de vendas. |
| **Could Have (Futuro)** | - Geração de copy de mensagem via LLM customizada | Melhoria contínua de abordagem. |
| **Won't Have (Fora do Escopo)** | - Planos de precificação SaaS, gateway de pagamento ou recursos multi-tenant para revenda externa | O software é 100% focado no uso pessoal/interno. |
