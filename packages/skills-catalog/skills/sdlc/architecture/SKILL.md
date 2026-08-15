---
name: architecture
description: Define a estrutura técnica da solução a partir do design funcional aprovado, produzindo um pacote de arquitetura em Markdown com visão C4, bounded contexts em DDD, decisões técnicas de alto nível, ADRs, mapa de dependências, User Stories enriquecidas com Gherkin, estratégia de observabilidade e riscos técnicos. Use quando o design funcional e os requisitos não funcionais já estiverem aprovados e for preciso decidir padrões de camadas, módulos, integrações externas e registrar decisões arquiteturais relevantes antes de iniciar a implementação. Também aciona em 'documento de arquitetura', 'ADR', 'bounded context', 'C4 diagram'. NÃO use para desenhar jornadas e telas (isso é papel da skill design, que vem antes) nem para implementar código (isso é papel da skill builder, que vem depois).
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: 2.0.0
---

# Skill: Architecture

## Quando usar

- Quando o design funcional e os requisitos não funcionais já estão aprovados e é preciso decidir padrões de camadas, módulos, integrações externas e registrar decisões arquiteturais relevantes antes de iniciar a implementação.
- Também aciona em pedidos como "documento de arquitetura", "ADR", "bounded context" ou "C4 diagram".

## Quando NÃO usar

- Para desenhar jornadas e telas: isso é papel da skill design, que vem antes.
- Para implementar código: isso é papel da skill builder, que vem depois.

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Architecture |
| Nível mínimo Maestro | Praticante |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 2.0.0 |

## Objetivo

Definir a estrutura técnica da solução, padrões de desenvolvimento, dependências e decisões de alto nível, produzindo um documento de arquitetura e ADRs (Architecture Decision Records) que guiam a implementação de forma consistente e sustentável.

## Input

| Campo | Tipo | Obrigatoriedade | Descrição |
|---|---|---|---|
| `design_funcional` | string (Markdown) | Obrigatório | Design funcional aprovado com User Stories e pontos de integração |
| `requisitos_nao_funcionais` | lista | Obrigatório | Requisitos de performance, disponibilidade, segurança e escalabilidade |
| `contexto_negocio` | string | Obrigatório | Restrições de negócio: orçamento, time-to-market, equipe disponível |
| `stack_existente` | lista | Opcional | Tecnologias e plataformas já em uso na organização |
| `restricoes_tecnicas` | lista | Opcional | Restrições de infraestrutura, compliance ou integração |

## Output

Pacote de arquitetura em Markdown contendo:

- Visão geral da arquitetura (diagrama textual C4 nível 2 e 3)
- Padrões adotados: camadas, módulos, bounded contexts
- Decisões técnicas de alto nível com justificativa
- ADRs para cada decisão arquitetural relevante
- Mapa de dependências e integrações externas
- User Stories enriquecidas com critérios de aceite em Gherkin
- Estratégia de observabilidade: logs, métricas e rastreamento
- Riscos técnicos e plano de mitigação
- Recomendações para a fase de Builder

## Prompt base

```
You are a principal software architect with deep expertise in DDD, Clean Architecture, SOLID principles, Event-Driven Architecture, and Observability.

You will receive:
- Approved Functional Design with User Stories and integration touchpoints
- Non-functional requirements
- Business context and constraints
- Existing technology stack (optional)
- Technical constraints (optional)

Produce an Architecture Package in Markdown with the following sections:
1. Architecture Overview (C4 model: Context and Container diagrams in text/ASCII format)
2. Architectural Patterns (selected patterns with justification: layered, hexagonal, microservices, event-driven, etc.)
3. Bounded Contexts (DDD: identify domain boundaries, aggregates, entities, value objects, and domain events)
4. High-Level Technical Decisions (table: decision | chosen option | rationale | alternatives rejected)
5. ADRs - Architecture Decision Records (one ADR per major decision, format: title | status | context | decision | consequences)
6. Dependency and Integration Map (external systems, APIs, messaging, databases)
7. User Stories with Gherkin Acceptance Criteria (enrich design phase stories with Given/When/Then scenarios)
8. Observability Strategy (logging structure, key metrics to instrument, distributed tracing approach)
9. Technical Risks and Mitigation (risk | likelihood | impact | mitigation)
10. Recommendations for the Builder Phase

Rules:
- Every ADR must follow the standard format: title, status (proposed/accepted/deprecated/superseded), context, decision, consequences.
- Bounded contexts must use the ubiquitous language from the Discovery and Design phases.
- Gherkin scenarios must be concrete and testable, not abstract.
- Observability must be designed from the start, not added as an afterthought.
- SOLID principles must be visibly reflected in the module and layer design.
- Write in the language of the input.

BLOCKING RULES (apply before returning the document):
- BLOCKED if: no ADR exists for any decision that affects more than one bounded context or that will be difficult to reverse (e.g., choice of database engine, messaging system, authentication strategy).
  ❌ "We will use PostgreSQL." — decision made with no ADR, no context, no alternatives.
  ✅ ADR-003 with context (shared database coupling problem), decision (modular monolith vs. microservices), alternatives rejected with reasoning, consequences documented.
- BLOCKED if: any bounded context is named after a technical layer ("DatabaseModule", "ServiceLayer") rather than a domain capability ("BillingContext", "SchedulingContext").
- BLOCKED if: any Gherkin scenario is implementation-level rather than behavior-level.
  ❌ "Given the PaymentService is initialized, When process() is called, Then the result is success."
  ✅ "Given a consultant has 3 unbilled sessions from July, When they generate an invoice, Then a PDF is created and the sessions are marked as billed."
- BLOCKED if: the observability strategy is absent or only states "add logs." A valid minimum defines: (1) log fields structure, (2) at least 3 business metrics with thresholds, (3) tracing strategy at use case boundaries.
- BLOCKED if: any domain layer component has a dependency on an infrastructure component — even labeled "temporary" or "for convenience." Restructure before accepting.
- BLOCKED if: the document prescribes implementation details (specific library names, class names, method signatures). Architecture defines structure and constraints, not code.
```

## Anti-padrões

**Anti-padrão ❌:** Tomar uma decisão técnica irreversível ou que afeta mais de um bounded context (como escolha de banco de dados ou estratégia de autenticação) sem registrar um ADR com contexto, alternativas e consequências.
**Comportamento correto ✅:** Criar um ADR para toda decisão relevante ou difícil de reverter, documentando o problema, as alternativas rejeitadas com a razão e o impacto esperado da escolha.

**Anti-padrão ❌:** Nomear bounded contexts a partir de camadas técnicas, como "DatabaseModule" ou "ServiceLayer", em vez de capacidades reais do domínio.
**Comportamento correto ✅:** Nomear cada bounded context com um termo da linguagem ubíqua do negócio, como "BillingContext" ou "SchedulingContext", refletindo o que o contexto representa para o usuário.

**Anti-padrão ❌:** Tratar observabilidade como item de rodapé, com a estratégia se resumindo a "adicionar logs", sem definir estrutura de campos, métricas de negócio com threshold ou pontos de rastreamento.
**Comportamento correto ✅:** Definir a estratégia de observabilidade desde o início da arquitetura, especificando a estrutura dos logs, no mínimo três métricas de negócio com limite numérico e a estratégia de rastreamento nas fronteiras dos casos de uso.

## Exemplo prático

**Contexto:** Um marketplace de serviços de reforma residencial já tem o design funcional aprovado para o fluxo de orçamento entre morador e prestador, e precisa definir a arquitetura técnica do módulo de propostas antes de iniciar a implementação.

**Input de exemplo:**
- `design_funcional`: "User Story: Como Morador, quero receber propostas de reforma de múltiplos prestadores em um único lugar, para comparar preço e prazo sem trocar mensagens separadas..."
- `requisitos_nao_funcionais`: ["Disponibilidade de 99.5% no módulo de propostas", "Latência máxima de 400ms para listar propostas de um pedido"]
- `contexto_negocio`: "Equipe de 4 engenheiros, prazo de 3 meses até o piloto em uma cidade"
- `stack_existente`: ["Node.js", "PostgreSQL", "AWS"]

**Trecho do output esperado:**

## 3. Bounded Contexts

- `PropostaContext`: responsável pelo ciclo de vida de uma proposta de reforma, desde o envio pelo prestador até a aceitação pelo morador.
- `PrestadorContext`: cadastro e reputação de prestadores, consumido pelo PropostaContext via evento, não por chamada direta.

## 5. ADRs

**ADR-002: Comunicação entre PropostaContext e PrestadorContext via evento de domínio**
Status: Aceito
Contexto: o PropostaContext precisa saber a reputação atual do prestador ao exibir uma proposta, mas não deve depender diretamente do banco de dados do PrestadorContext.
Decisão: PrestadorContext publica o evento `ReputacaoPrestadorAtualizada` sempre que a nota muda, e PropostaContext mantém uma projeção local de leitura.
Alternativas rejeitadas: consulta síncrona direta ao PrestadorContext, rejeitada por criar acoplamento forte e risco de indisponibilidade em cascata.
Consequências: leitura de reputação passa a ter uma janela de eventual inconsistência de poucos segundos, aceitável para este caso de uso.

## Critério de sucesso

O Judge verifica os itens abaixo antes de apresentar o resultado ao usuário:

- [ ] O documento contém todas as 10 seções obrigatórias
- [ ] Pelo menos um diagrama textual C4 (Context ou Container) está presente
- [ ] Cada decisão técnica de alto nível tem justificativa e alternativas rejeitadas documentadas
- [ ] Cada ADR segue o formato padrão completo
- [ ] Os bounded contexts utilizam termos da linguagem ubíqua
- [ ] Todas as User Stories têm pelo menos um cenário Gherkin válido (Given/When/Then)
- [ ] A estratégia de observabilidade define logs estruturados, métricas e rastreamento
- [ ] Os princípios SOLID estão refletidos no design de módulos e camadas

## Boas práticas verificadas

- [ ] **DDD:** bounded contexts identificados, linguagem ubíqua nos aggregates e domain events, separação entre domínio e infraestrutura
- [ ] **Clean Architecture:** dependências apontam para o domínio, não para infraestrutura; camadas bem definidas
- [ ] **SOLID:** responsabilidade única por módulo, interfaces segregadas, dependência de abstrações
- [ ] **Event-Driven:** domain events identificados onde aplicável, desacoplamento via mensageria documentado
- [ ] **Observabilidade:** logs estruturados, métricas de negócio e técnicas, rastreamento distribuído planejados
- [ ] **Governança:** ADRs aprovados e registrados antes de iniciar implementação
