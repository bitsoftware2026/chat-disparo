# BACKLOG 2.0 — User Stories (LeadMap Pro)

## Visão Geral das User Stories
Decomposição funcional atômica do **LeadMap Pro 2.0** orientada ao fluxo de prospecção interna da Software House.

---

## 🟢 Épico 01: Live Google Maps Search Engine

### `US-01`: Busca no Google Maps por Região & Palavra-chave
- **Como** SDR / Prospector Interno,
- **Quero** buscar empresas no Google Maps por palavra-chave (ex: "Logística"), cidade e raio em quilômetros,
- **Para** identificar oportunidades comerciais em determinada área geográfica em tempo real.

### `US-02`: Exibição de Pins e Cards do Google Places no Mapa Interativo
- **Como** SDR / Prospector Interno,
- **Quero** visualizar os marcadores no mapa interativo com cards de resumo (Nome, Rating, Categoria, Website, Telefone),
- **Para** selecionar rapidamente quais estabelecimentos avançarão para a esteira de enriquecimento.

---

## 🔵 Épico 02: Deep Web Scraping & Tech Gap Diagnostic Engine

### `US-03`: Extração de Dados Cadastrais & QSA via Playwright + BeautifulSoup
- **Como** SDR / Prospector Interno,
- **Quero** disparar a extração assíncrona de CNPJ, Quadro de Sócios (QSA) e dados cadastrais do lead,
- **Para** obter o nome completo e contato direto dos sócios e decisores da empresa.

### `US-04`: Auditoria Tecnográfica de Website (Tech Gap Diagnostic)
- **Como** Account Executive (AE),
- **Quero** auditar automaticamente se o site possui App Mobile publicado, Portal de Clientes, SSL ativo, boa pontuação de SEO, responsividade e tags de rastreamento,
- **Para** identificar o déficit tecnológico da empresa e gerar o Tech Gap Score (0-100).

---

## 🟠 Épico 03: Mini CRM Nativo & Sincronização com Supabase CRM

### `US-05`: Gestão de Funil no Mini CRM Nativo (Kanban Drag-and-Drop)
- **Como** SDR / Prospector Interno,
- **Quero** mover cards de leads entre as colunas (*Descoberto*, *Enriquecido*, *Em Cadência*, *Reunião Agendada*, *Fechado*),
- **Para** organizar visualmente o andamento da prospecção.

### `US-06`: Sincronização de Lead Enriquecido com o Supabase CRM
- **Como** Tech Lead / CEO,
- **Quero** que os dados enriquecidos (QSA, Tech Gap, Variáveis de Abordagem) sejam enviados automaticamente para o Supabase CRM interno em tempo real via Webhook/API,
- **Para** manter a base central de vendas da Software House sempre atualizada.

---

## 🟣 Épico 04: Engine de Prospecção Ativa via WhatsApp (Evolution API)

### `US-07`: Disparo de Mensagem Personalizada via WhatsApp (Evolution API)
- **Como** SDR / Prospector Interno,
- **Quero** disparar mensagens personalizadas via WhatsApp contendo variáveis dinâmicas (ex: `{{nome_socio}}`, `{{tech_gap_resumo}}`, `{{site_url}}`, `{{site_rating}}`),
- **Para** abordar o decisor com um argumento irrecusável sobre o problema de software/site da empresa dele.

### `US-08`: Registro de Log Cronológico com Sync Supabase
- **Como** SDR e AE,
- **Quero** visualizar a timeline de interações e status de resposta do WhatsApp diretamente no lead e sincronizado no Supabase CRM,
- **Para** acompanhar o histórico de conversação até o agendamento da reunião.
