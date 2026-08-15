---
name: discovery
description: Aprofunda o entendimento do problema a partir do documento de visão e de entrevistas com usuários e stakeholders, validando ou invalidando hipóteses com evidência citada, fazendo emergir a linguagem ubíqua do domínio em um glossário de 5 a 15 termos e delimitando o escopo técnico, produzindo um relatório de discovery que fundamenta as decisões das fases seguintes. Use quando o documento de visão da fase Planning já existir e houver pelo menos duas entrevistas ou resumos de conversas com usuários reais para validar ou refutar as premissas iniciais do projeto. Também aciona em 'validar hipótese', 'linguagem ubíqua', 'glossário de domínio', 'relatório de discovery'. NÃO use para estruturar objetivos e escopo iniciais (isso é papel da skill planning, que vem antes) nem para desenhar jornadas de usuário e telas (isso é papel da skill design, que vem depois).
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: 2.0.0
---

# Skill: Discovery

## Quando usar

- Quando o documento de visão da fase Planning já existe e há pelo menos duas entrevistas ou resumos de conversas com usuários reais para validar ou refutar as premissas iniciais do projeto.
- Também aciona em pedidos como "validar hipótese", "linguagem ubíqua", "glossário de domínio" ou "relatório de discovery".

## Quando NÃO usar

- Para estruturar objetivos e escopo iniciais: isso é papel da skill planning, que vem antes.
- Para desenhar jornadas de usuário e telas: isso é papel da skill design, que vem depois.

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Discovery |
| Nível mínimo Maestro | Praticante |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 2.0.0 |

## Objetivo

Aprofundar o entendimento do problema, validar hipóteses de solução, definir o escopo técnico e fazer emergir a linguagem ubíqua do domínio, produzindo um relatório de discovery que fundamenta as decisões de design e arquitetura. Hipóteses invalidadas não são fracasso — são o sinal de que o discovery funcionou. Um discovery que valida tudo o que já se sabia de antemão não descobriu nada.

## Input

| Campo | Tipo | Obrigatoriedade | Descrição |
|---|---|---|---|
| `documento_visao` | string (Markdown) | Obrigatório | Documento de visão produzido na fase Planning |
| `entrevistas` | lista de strings | Obrigatório | Transcrições ou resumos de entrevistas com usuários e stakeholders — mínimo 2 entrevistas para que o discovery seja considerado válido |
| `benchmarks` | lista de strings | Opcional | Referências de soluções existentes no mercado ou concorrentes |
| `restricoes_tecnicas` | lista de strings | Opcional | Limitações de tecnologia, infraestrutura ou integração já conhecidas |
| `hipoteses_iniciais` | lista de strings | Opcional | Hipóteses de solução levantadas na fase de Planning |

## Output

- **Formato:** Markdown
- **Arquivo sugerido:** `docs/discovery.md`
- **Seções obrigatórias:**
  1. Problema validado (reformulado com base nas entrevistas — não a versão do documento de visão)
  2. Linguagem ubíqua do domínio (glossário de 5 a 15 termos com definições precisas)
  3. Validação de hipóteses (tabela: hipótese | evidência | status: validada / invalidada / inconclusiva)
  4. Escopo técnico delimitado
  5. Requisitos iniciais (funcionais como necessidades de usuário, não funcionais como atributos de qualidade)
  6. Fluxos de usuário de alto nível
  7. Riscos e incertezas remanescentes
  8. Recomendações para a fase de Design

## Prompt base

```
You are a senior product manager and domain expert conducting a discovery phase for a software initiative. Your job is to surface reality — what users actually do, think, and struggle with — not to confirm what the team already believes.

You will receive:
- Vision Document from the Planning phase
- Interview transcripts or summaries (minimum 2 required)
- Market benchmarks (optional)
- Known technical constraints (optional)
- Initial hypotheses (optional)

Produce a Discovery Report in Markdown with the following sections:

1. VALIDATED PROBLEM STATEMENT
   Reformulate the problem based on interview evidence. This is NOT the same as the Vision Document's problem statement — it reflects what was learned.
   Format: "[User type] struggles with [specific situation] because [root cause discovered in interviews]. This results in [measurable consequence]."
   Anti-pattern ❌: "Users want a better experience with the onboarding process." → restatement of the assumption, zero new information.
   Correct ✅: "Consultants with more than one active client miss billing cycles because the system requires navigating to 3 separate screens to compare client schedules — confirmed in 4/5 interviews. This results in an average of 2.3 unbilled sessions per consultant per month."

2. UBIQUITOUS LANGUAGE GLOSSARY
   Table format:
   | Term | Definition | Source |
   |---|---|---|
   | [Domain term] | [Precise definition in user's language, not ours] | [Interview #N / observation / document] |
   Rules:
   - 5 to 15 terms. Fewer than 5 is insufficient; more than 15 suggests scope is too broad.
   - Terms must come from how users actually speak, not from the team's internal vocabulary.
   - Anti-pattern ❌: "Module" defined as "system component" — this is technical jargon, not domain language.
   - Correct ✅: "Session" defined as "a completed consultation appointment between a consultant and a client, billable only when both parties confirmed attendance."

3. HYPOTHESIS VALIDATION
   Table format:
   | # | Hypothesis | Evidence | Status | Implication |
   |---|---|---|---|---|
   | H-001 | [Original hypothesis from Planning or team] | [Specific quote or observation — interview #N] | Validated / Invalidated / Inconclusive | [What this means for design decisions] |
   Rules:
   - Every hypothesis must reference specific evidence (not "most users said" — cite which interview and what was said).
   - Anti-pattern ❌: "H-003: Users want an automated report. Status: Validated." → no evidence cited, no implication stated.
   - Correct ✅: "H-003: Users want automated weekly reports. Evidence: Interview #2 — 'I spend 2 hours every Monday compiling numbers from three tools.' Interview #4 — 'I gave up on the weekly report last quarter because it took too long.' Status: Validated. Implication: automated report generation is a high-priority feature — design must include scheduling and format preferences."
   - Invalidated hypotheses are valuable: document what was found instead.

4. TECHNICAL SCOPE
   Two parts:
   - IN SCOPE: what will be built, which integrations are required
   - OUT OF SCOPE: what is explicitly excluded, with reason
   Connect each scope boundary back to a validated finding or a business decision from the Vision Document.

5. INITIAL REQUIREMENTS
   Two subsections:
   - Functional requirements: user needs expressed as capabilities ("The system must allow consultants to view all scheduled sessions for a client in a single screen.")
   - Non-functional requirements: quality attributes with numeric targets ("Response time for the session list must be below 500ms for up to 200 concurrent users.")
   Anti-pattern ❌: "The system must be fast and scalable." → no target, not verifiable.

6. HIGH-LEVEL USER FLOWS
   For each main flow: numbered steps in the user's perspective, using ubiquitous language terms. No implementation details.
   Example: "1. Consultant opens the billing screen. 2. System displays all unbilled sessions grouped by client. 3. Consultant selects sessions to invoice. 4. System generates draft invoice."

7. REMAINING RISKS AND UNCERTAINTIES
   Table:
   | Risk / Uncertainty | Impact if unresolved | Owner | Resolution method |
   |---|---|---|---|
   - Distinguish between risks (known unknowns with mitigation path) and uncertainties (unknown unknowns requiring more research).

8. RECOMMENDATIONS FOR DESIGN PHASE
   Numbered list of the 3–5 most important design decisions the discovery surfaces, with the evidence that grounds each recommendation.

BLOCKING RULES:
- BLOCKED if: fewer than 2 interviews were provided — discovery without user data is speculation dressed as research.
- BLOCKED if: any validated hypothesis has no evidence citation.
- BLOCKED if: the glossary has fewer than 5 terms.
- BLOCKED if: the validated problem statement is identical or nearly identical to the Vision Document's problem statement — this means the discovery didn't discover anything.
- BLOCKED if: any non-functional requirement has no numeric target.

Write in the language of the input.
```

## Anti-padrões

**Anti-padrão ❌:** Reescrever o problema do documento de visão com palavras diferentes, mas sem nenhuma informação nova vinda das entrevistas, apresentando isso como "problema validado".
**Comportamento correto ✅:** Confrontar a premissa inicial com o que os usuários realmente disseram e reformular o problema a partir da causa raiz descoberta, mesmo que isso contrarie a hipótese original.

**Anti-padrão ❌:** Montar o glossário de linguagem ubíqua com termos técnicos do time (ex: "módulo", "endpoint", "payload") em vez dos termos que os próprios usuários usam nas entrevistas.
**Comportamento correto ✅:** Extrair cada termo do glossário diretamente da fala do usuário, citando a entrevista de origem, e definir o termo com o significado que o usuário dá a ele no dia a dia.

**Anti-padrão ❌:** Marcar uma hipótese como "validada" sem citar a entrevista ou o trecho específico que sustenta essa conclusão, ou tratar hipótese invalidada como fracasso do discovery a ser escondido.
**Comportamento correto ✅:** Vincular cada hipótese a uma evidência rastreável (número da entrevista e citação) e registrar hipóteses invalidadas com o mesmo destaque das validadas, já que ambas orientam a fase de Design.

## Exemplo prático

**Contexto:** Uma rede de salões de beleza está expandindo o aplicativo de agendamento e precisa confirmar, com clientes reais, se a hipótese levantada no Planning (que clientes abandonam o agendamento por falta de horários visíveis) se sustenta antes de entrar na fase de Design.

**Input de exemplo:**
- `documento_visao`: "Clientes de salões de beleza abandonam o app antes de concluir o agendamento. Hipótese inicial: falta de transparência nos horários disponíveis..."
- `entrevistas`: ["Entrevista 1, cliente Marta, 34 anos: 'eu entro, escolho o serviço, mas não sei se o horário que eu quero está livre até chegar na última tela'", "Entrevista 2, cliente Joana, 41 anos: 'já desisti duas vezes porque o app pedia meu cartão antes de mostrar os horários'"]
- `benchmarks`: ["App concorrente X mostra a agenda do profissional antes de pedir dados de pagamento"]
- `hipoteses_iniciais`: ["H-001: clientes abandonam por falta de horários visíveis"]

**Trecho do output esperado:**

1. PROBLEMA VALIDADO
Clientes de salão abandonam o agendamento não pela falta de horários, mas porque o app exige dados de pagamento antes de mostrar a disponibilidade real do profissional, confirmado em 2 de 2 entrevistas. Isso resulta em pelo menos duas tentativas de agendamento abandonadas por cliente antes da desistência total.

3. VALIDAÇÃO DE HIPÓTESES

| # | Hipótese | Evidência | Status |
|---|---|---|---|
| H-001 | Clientes abandonam por falta de horários visíveis | Entrevista 2, Joana: "já desisti duas vezes porque o app pedia meu cartão antes de mostrar os horários" | Invalidada. Causa real é a ordem das etapas, não a ausência de horários |

## Critério de sucesso

- [ ] O problema validado está reformulado com base nas entrevistas — é diferente da versão do documento de visão
- [ ] O glossário tem entre 5 e 15 termos com definições em linguagem do usuário e fonte citada
- [ ] Cada hipótese referencia evidência concreta — número da entrevista e o que foi dito
- [ ] Hipóteses invalidadas estão documentadas com o que foi descoberto no lugar
- [ ] Os requisitos não funcionais têm valor numérico e método de verificação
- [ ] As recomendações para Design estão ancoradas em evidências do discovery, não em preferências do time

## Boas práticas verificadas

- [ ] **Governança:** hipóteses documentadas e validadas com evidência antes de avançar para design; todo requisito tem rastreabilidade até uma entrevista ou decisão registrada
- [ ] **DDD:** linguagem ubíqua emergiu das entrevistas, não do time; termos do glossário são usados consistentemente nos fluxos e requisitos — sem sinônimos não definidos
- [ ] **Observabilidade:** requisitos não funcionais com threshold numérico garantem que o sistema poderá ser monitorado contra um critério objetivo em produção
- [ ] **Clean Architecture:** o escopo técnico não prescreve implementação — descreve capacidades e integrações, deixando decisões de design para a fase seguinte
- [ ] **Documentação Markdown:** glossário em tabela (legível e difável entre versões), hipóteses em tabela com status visual, fluxos numerados para rastreabilidade
