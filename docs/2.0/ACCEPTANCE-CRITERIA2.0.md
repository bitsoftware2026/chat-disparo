# ACCEPTANCE-CRITERIA 2.0 — Contratos BDD / Gherkin (LeadMap Pro)

## Visão Geral
Este documento define os **Critérios de Aceite Binários no padrão BDD / Gherkin** para cada User Story do **LeadMap Pro 2.0**. Estes cenários servem de base para os testes automatizados da **@judith** e implementação pelos desenvolvedores (**@carol** e **@rj**).

---

## 🟢 Épico 01: Live Google Maps Search Engine

### `US-01`: Busca no Google Maps por Região & Palavra-chave

```gherkin
Cenário: Busca realizada com sucesso retornando estabelecimentos do Google Maps
  Dado que o SDR está na tela de prospecção do mapa
  E preenche o campo "Palavra-chave" com "Distribuidora"
  E seleciona a cidade "São Paulo" com raio de "5 km"
  Quando clicar no botão "Buscar no Google Maps"
  Então o sistema deve realizar a chamada à API do Google Places / Scraper em até 3000ms
  E renderizar os marcadores no mapa interativo
  E exibir a contagem de estabelecimentos encontrados na barra lateral.

Cenário: Busca sem resultados para os parâmetros informados
  Dado que o SDR realiza uma busca por uma palavra-chave inexistente "XyZ99123"
  Quando o sistema finalizar a consulta no Google Maps
  Então deve exibir uma mensagem "Nenhum estabelecimento encontrado nesta região"
  E manter o estado do mapa limpo.
```

---

### `US-02`: Exibição de Pins e Cards do Google Places

```gherkin
Cenário: Exibição detalhada de card de estabelecimento ao clicar no pin do mapa
  Dado que o mapa exibe os pins de estabelecimentos encontrados
  Quando o SDR clicar em um marcador do mapa
  Então a gaveta lateral (Drawer) deve abrir em até 200ms
  E exibir o Nome da Empresa, Rating Google, Categoria Comercial, Telefone, Website e Endereço Completo
  E apresentar o botão "Adicionar ao Enriquecimento".
```

---

## 🔵 Épico 02: Deep Web Scraping & Tech Gap Diagnostic Engine

### `US-03`: Extração de Dados Cadastrais & QSA via Playwright + BeautifulSoup

```gherkin
Cenário: Enriquecimento completo de CNPJ e Quadro de Sócios (QSA)
  Dado que um lead foi selecionado para enriquecimento
  Quando o worker assíncrono (BullMQ + Playwright + BeautifulSoup) processar o CNPJ da empresa
  Então deve extrair a Razão Social, Nome Fantasia, Data de Abertura e Capital Social
  E extrair a lista de Sócios do QSA com nome e qualificação
  E atualizar o status do lead para "Enriquecido" no banco de dados.

Cenário: Tratamento de erro quando o CNPJ for inválido ou não encontrado
  Dado que o sistema tenta enriquecer um lead com CNPJ inexistente
  Quando o scraper falhar na consulta pública
  Então o worker deve realizar 3 tentativas com Exponential Backoff
  E registrar o erro com tag "CNPJ_NOT_FOUND" sem travar a fila principal.
```

---

### `US-04`: Auditoria Tecnográfica de Website (Tech Gap Diagnostic)

```gherkin
Cenário: Identificação de déficits tecnológicos e cálculo do Tech Gap Score
  Dado que o Playwright executa a varredura na URL do website do lead
  Quando verificar que a empresa NÃO possui App Mobile em lojas públicas
  E verificar que a empresa NÃO possui certificado SSL ativo
  E o score de SEO e Responsividade Mobile for inferior a 60/100
  Então o algoritmo deve calcular um Tech Gap Score acima de 75/100
  E gerar a tag visual "Alta Oportunidade de Software" na ficha do lead.
```

---

## 🟠 Épico 03: Mini CRM Nativo & Sincronização com Supabase CRM

### `US-05`: Gestão de Funil no Mini CRM Nativo (Kanban Drag-and-Drop)

```gherkin
Cenário: Transição de lead entre estágios no Kanban
  Dado que o lead "Distribuidora Silva" está na coluna "Enriquecido"
  Quando o SDR arrastar o card para a coluna "Em Cadência"
  Então o sistema deve atualizar o status no banco de dados em até 100ms
  E emitir a notificação em tempo real de alteração de estágio.
```

---

### `US-06`: Sincronização de Lead Enriquecido com o Supabase CRM

```gherkin
Cenário: Sincronização automática via Webhook para o Supabase CRM
  Dado que um lead atingiu o status "Enriquecido"
  Quando o evento de sync for disparado
  Então o webhook deve enviar o payload JSON completo contendo (Dados Cadastrais, QSA, Tech Gap Score, URL, Phone, Rating) ao Supabase CRM
  E receber o status HTTP 200/201 de confirmação
  E registrar a flag `supabase_synced = true` no LeadMap Pro.
```

---

## 🟣 Épico 04: Engine de Prospecção Ativa via WhatsApp (Evolution API)

### `US-07`: Disparo de Mensagem Personalizada via WhatsApp (Evolution API)

```gherkin
Cenário: Disparo de mensagem enriquecida de WhatsApp com variáveis dinâmicas
  Dado que o SDR seleciona a cadência de abordagem de WhatsApp para o sócio "Carlos"
  E o lead possui as variáveis `{{empresa_nome}}`, `{{tech_gap_resumo}}`, `{{site_url}}`, `{{site_rating}}`
  Quando clicar em "Enviar Mensagem via Evolution API"
  Então o sistema deve substituir todas as variáveis dinâmicas pelos dados reais do lead
  E enviar a requisição de mensagem via Evolution API
  E registrar a mensagem enviada no log cronológico do lead.
```

---

### `US-08`: Registro de Log Cronológico com Sync Supabase

```gherkin
Cenário: Registro unificado do histórico de prospecção
  Dado que uma mensagem de WhatsApp foi enviada com sucesso
  Quando a Evolution API retornar o callback de entrega
  Então a timeline do lead deve registrar o evento com data/hora e conteúdo enviado
  E disparar a sincronização desse log para a tabela de histórico do Supabase CRM.
```
