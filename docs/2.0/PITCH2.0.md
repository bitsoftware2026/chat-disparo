# PITCH 2.0 — LeadMap Pro (Prospecção Ativa B2B Estado da Arte)

## 🎯 1. Visão do Produto
O **LeadMap Pro 2.0** é a plataforma definitiva de **Prospecção Ativa B2B e Engine de Qualificação Tecnológica** com CRM Kanban integrado, desenhada especificamente para **Software Houses, Agências Web, Consultorias de TI e Produtoras de SaaS/Dashboards/Apps**.

Diferente de extratores genéricos de CNPJ ou listas frias sem contexto, o LeadMap Pro combina **geolocalização em tempo real via Google Maps**, **Scraping Deep Web (dados cadastrais, sócios e tech stack)**, **qualificação automática por algoritmo (Tech Gap Score)**, **envio direto ao CRM** e **automação de cadências de prospecção ativa**.

---

## 🏬 2. ICP (Perfil de Cliente Ideal) & Personas

### Primary ICP:
- Software Houses, Agências de TI, Dev Shops e Agências Web que vendem projetos de **R\$ 10k a R\$ 150k+** (Desenvolvimento de Apps Mobile, Reformulação de Sistemas Legados, Portais de Clientes, SaaS Sob Medida e Dashboards Executivos).

### Personas Operacionais:
1. **SDR / BDR (Prospecção Ativa)**: Precisa encontrar empresas locais/regionais em segundos, ver se possuem site ruim ou sem App, extrair WhatsApp/e-mail do sócio e iniciar cadência de abordagem.
2. **Closer / Account Executive**: Precisa ver a ficha completa de auditoria diagnóstica (Tech Gap) para chegar na reunião de vendas sabendo exatamente qual o problema técnico do cliente.
3. **Head of Sales / CEO**: Precisa de um pipeline Kanban visual com métricas claras de conversão, LTV/CAC e exportação/sincronização via Webhook para CRMs existentes.

---

## 💡 3. A Dor Central (O Problema do Mercado)
1. **Listas Genéricas e Mortas**: Ferramentas de prospect comuns entregam dados desatualizados (apenas CNPJ/telefone fixo), resultando em 90% de cold calls para secretárias ou números inativos.
2. **Cegueira Tecnológica do Lead**: Dificuldade em saber *quais* empresas realmente precisam de software. O SDR descobre a maturidade digital do lead apenas no meio da chamada de vendas.
3. **Falta de Integração e Automação de Abordagem**: O processo tradicional é fragmentado — busca no Google Maps manual ➔ copia dados no Excel ➔ busca CNPJ em outro site ➔ manda e-mail na mão ➔ cria card no CRM.

---

## ⚡ 4. Proposta Única de Valor (UVP 2.0)
> *"Identifique em segundos empresas no Google Maps com déficits tecnológicos reais, enriqueça com dados de decisores e sócios, e execute cadências de prospecção ativa com CRM Kanban integrado."*

---

## 🚀 5. Os 4 Pilares da Engine 2.0 (Estado da Arte)

```
┌──────────────────────────────────────────────────────────────────────────────────────────┐
│                                  LEADMAP PRO 2.0 ENGINE                                  │
├───────────────────────┬─────────────────────────┬──────────────────────┬─────────────────┤
│ 1. GOOGLE MAPS SEARCH │ 2. FULL SCRAPING & DEEP │ 3. CRM PIPELINE &    │ 4. ACTIVE       │
│    LIVE PLACES ENGINE │    TECH GAP INSPECTION  │    WEBHOOK SYNC      │    OUTREACH     │
└───────────────────────┴─────────────────────────┴──────────────────────┴─────────────────┤
                                            │                                              
                                            ▼                                              
                        ┌──────────────────────────────────────┐                           
                        │ PostGIS + PostgreSQL + BullMQ Workers│                           
                        └──────────────────────────────────────┘                           
```

### Pillar 1: Google Maps Live Places Engine
- Busca por qualquer palavra-chave (ex: *"Hospital"*, *"Logística"*, *"Distribuidora"*, *"Restaurante"*) com filtro de raio geográfico (km) ou bounding box no mapa interativo.
- Extração de Place ID, Rating, Total de Avaliações, Endereço Completo, Coordenadas Exatas, Website, Horários e Fotos.

### Pillar 2: Deep Web Scraping & Tech Gap Diagnostic (Full Enrichment)
- **Receita & Quadro Societário (QSA)**: Raspagem de CNPJ, Data de Abertura, Porte, Capital Social, Sócios e Administradores com e-mail/WhatsApp direto.
- **Digital Footprint & Tech Stack Inspection**:
  - Presença de App Mobile publicado (Google PlayStore / Apple AppStore).
  - Presença de Portal de Cliente / Área de Membros Web.
  - Análise de infraestrutura: Certificado SSL, Velocidade, Mobile, Ausência de Google Tag Manager/Pixels de Automação, SEO e Responsividade.
- **Tech Gap Score (0-100)**: Algoritmo que calcula o grau de necessidade de software do lead (Quanto maior o faturamento/porte e menor a presença digital, maior a pontuação de oportunidade).

### Pillar 3: CRM Pipeline & Multi-CRM Sync Engine
- **Kanban Integrado de Oportunidades**: Estágios nativos (*Descoberto* ➔ *Enriquecido* ➔ *Em Cadência* ➔ *Reunião Agendada* ➔ *Proposta Enviada* ➔ *Fechado*).
- **Mini CRM nativo com gerenciamento de funil**: 
    - Sincronização em tempo real com o Supabase CRM via Webhooks, com payload enriquecido no leadmap pro.

### Pillar 4: Active Outreach Engine (Automação de Abordagem)
- **Sequências Multicanal (WhatsApp)**:
  - Disparo de mensagens via Evolution API.
    - Envio de mensagem com payload enriquecido com dados do lead, diagnóstico de tech gap.
- **Log Cronológico de Contatos com Sync CRM supabase**: Registro centralizado de todas as interações e status de resposta por Lead.

---

## 🔄 6. Core Value Loop
**Busca no Google Maps em Tempo Real** ➔ **Full Scraping playwright + beautiful soup (CNPJ, Sócios, Tech Gap Score)** ➔ **Mover para o Kanban CRM e Sync CRM supabase** ➔ **Disparo de Cadência Ativa (WhatsApp)** ➔ **Agendamento de Reunião & Fechamento de Contrato de Software**.
