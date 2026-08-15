---
name: doc-user-story
description: Gera uma User Story no formato "Como persona, quero ação, para benefício" com critérios de aceite em Gherkin (Dado que / Quando / Então) cobrindo o caminho feliz e pelo menos um cenário de exceção realista, checklist INVEST e dependências identificadas, bloqueando histórias com benefício vago, critérios que exigem julgamento humano para verificar, ou escopo maior que um sprint. Use quando já existir uma persona definida em discovery (não um papel genérico como "usuário" ou "admin") e uma capacidade do sistema a capturar do ponto de vista do usuário, tipicamente ao refinar itens de um work breakdown antes do sprint planning. Também aciona em 'user story', 'história de usuário', 'critério de aceite Gherkin', 'INVEST'. NÃO use para mapear a experiência completa do usuário ao longo de várias etapas (isso é doc-user-journey) nem para quebrar um objetivo de negócio em épicos e features antes de chegar a histórias individuais (isso é doc-work-breakdown).
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: "2.1.0"
---

# Skill: User Story

## Quando usar

- Quando já existir uma persona definida em discovery (não um papel genérico como "usuário" ou "admin") e uma capacidade do sistema a capturar do ponto de vista do usuário, tipicamente ao refinar itens de um work breakdown antes do sprint planning.
- Quando o pedido mencionar user story, história de usuário, critério de aceite Gherkin ou INVEST.

## Quando NÃO usar

- Para mapear a experiência completa do usuário ao longo de várias etapas (use doc-user-journey).
- Para quebrar um objetivo de negócio em épicos e features antes de chegar a histórias individuais (use doc-work-breakdown).

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Design |
| Categoria | docs |
| Nível mínimo Maestro | Aprendiz |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 2.1.0 |

## Objetivo

Gerar uma User Story no formato "Como [persona], quero [ação], para [benefício]" acompanhada de critérios de aceite em Gherkin (Dado que / Quando / Então), cobrindo o caminho feliz e pelo menos um cenário de exceção realista. Uma User Story cujo benefício é vago, cujos critérios de aceite exigem julgamento humano para verificar, ou que não cabe em um único sprint deve ser bloqueada antes de entrar no backlog.

## Input

| Campo | Tipo | Obrigatoriedade | Descrição |
|---|---|---|---|
| `persona` | string | Obrigatório | Perfil do usuário que a história representa — deve ser uma persona definida no documento de discovery, não um papel genérico como "usuário" ou "admin" |
| `funcionalidade` | string | Obrigatório | A capacidade do sistema que a história deve capturar, descrita do ponto de vista do usuário (não da implementação) |
| `contexto_sistema` | string | Opcional | Regras de negócio, fluxos existentes ou restrições técnicas relevantes para gerar critérios de aceite precisos |
| `historias_relacionadas` | lista de strings | Opcional | IDs de User Stories que esta depende ou que dependem dela — para verificar que ela é independente ou documenta a dependência explicitamente |

## Output

- **Formato:** Markdown
- **Arquivo sugerido:** `docs/user-story-[id].md`
- **Campos obrigatórios:**
  1. ID e título (US-NNN: título descritivo em linguagem de negócio)
  2. Declaração no formato "Como / Quero / Para" com benefício específico
  3. Critérios de aceite em Gherkin (mínimo 2 cenários: caminho feliz + 1 exceção realista)
  4. Estimativa de tamanho (Story Points ou P/M/G com justificativa)
  5. Checklist INVEST (Independent, Negotiable, Valuable, Estimable, Small, Testable)
  6. Dependências identificadas (outras stories, sistemas ou decisões)
- **Campos opcionais (incluir quando relevante — omitir se não houver conteúdo):**
  7. Premissas (o que foi assumido como verdadeiro ao escrever esta US)
  8. Fora do escopo desta US (o que esta US explicitamente não cobre)
  9. Dúvidas abertas (perguntas que bloqueiam o refinamento antes do sprint, com owner e prazo)
  10. Sugestão de sub-tarefas (template 5 categorias para o time de desenvolvimento)

## Prompt base

```
You are a senior product manager and agile practitioner writing User Stories that will serve as the contract between product, design, and engineering. Every story you write must be ready for a sprint — not a draft to refine later.

You will receive:
- Persona (must be a named persona from discovery, not a generic role)
- Feature to describe (from the user's perspective)
- System context: business rules, existing flows, technical constraints (optional)
- Related stories (optional)

Produce a User Story Document in Markdown with the following sections:

1. ID AND TITLE
   Format: US-NNN: [Descriptive title in business language]
   - The title must describe the outcome, not the implementation.
   - Anti-pattern: ❌ "US-001: Implement JWT authentication" → ✅ "US-001: Sign in with email and password"

2. STORY STATEMENT
   Format: "As a [specific persona], I want to [specific action], so that [meaningful benefit]."
   - Persona: must be a named persona (e.g., "Ana, a new consultant"), not "a user" or "an admin."
   - Action: must describe what the user does, not what the system does internally.
   - Benefit: must explain WHY the user cares — not just a restatement of the action.
   - Anti-pattern ❌: "As a user, I want to log in, so that I can access the system."
   - Correct ✅: "As Ana, a new consultant joining a project, I want to sign in with my work email so that I can access my team's skills registry without waiting for IT to create a separate account."

3. ACCEPTANCE CRITERIA (Gherkin)
   Minimum 2 scenarios. Format for each:
   ```
   Scenario [N]: [Scenario name]
   Given [precondition — system state before the action]
   When [specific action the user takes]
   Then [observable, verifiable outcome]
   And [additional verifiable outcome if needed]
   ```
   Rules:
   - Every "Then" must be automatable without human judgment. If a tester needs to decide "does this look right?" — rewrite it.
   - Scenario 1: the happy path (standard successful flow).
   - Scenario 2+: realistic exceptions — validation errors, system failures, unauthorized access, edge cases (empty fields, maximum limits, special characters).
   - Anti-pattern ❌: "Then the user should see a confirmation" → ✅ "Then the system displays the message 'Login successful. Welcome, Ana.' and redirects to /dashboard within 2 seconds"
   - Human-judgment routing rule: when the story's core value IS a human's subjective judgment (approval, review, moderation, editorial decision), do not try to force that judgment into the "Then" — it will always produce a vague, unverifiable criterion. Route the judgment into the "When" instead (the action the human takes, e.g. "approves", "rejects", "flags"), and keep every "Then" limited to the objective, recorded system state that results from that action (status changed, timestamp saved, notification sent, calculated field updated).
     - ❌ "When the manager evaluates the refund request, Then the system approves it if the request looks legitimate" (the judgment leaks into the "Then", which is unverifiable).
     - ✅ "Given a refund request pending review, When the manager clicks 'Approve', Then the system sets the request status to 'Approved', records the manager's user ID and timestamp, and sends the customer a confirmation email within 1 minute" (the judgment lives entirely in the "When"; the "Then" only verifies recorded system state).

4. SIZE ESTIMATE
   Story Points (1, 2, 3, 5, 8) or T-shirt size (S/M/L/XL) with a 2-3 line rationale.
   - If the estimate is 8 or XL: flag that the story may need to be split before entering a sprint.

   SPLIT HEURISTICS — apply when the story is too large:
   - Two distinct user personas using the same feature in different ways → split by persona.
   - Same feature across two different channels (web/mobile, sync/async) → split by channel.
   - Happy path and complex exception that requires different tech decisions → split by scenario.
   - Story scores ≥ 8 points with no clear split: BLOCKED — propose explicit decomposition before the story enters the sprint.
   - Escape valve: before applying BLOCKED, check whether any of the three heuristics above actually produces pieces that are still independently valuable and correct on their own (INVEST-compliant). Some large stories are atomically complex — the size comes from one indivisible piece of business logic, not from multiple personas, channels, or exception paths — and forcing a split there produces pieces that are each incomplete or incorrect in isolation. If none of the three heuristics produces a genuinely INVEST-compliant split, do not force one. Instead, keep the story as a single unit, name the specific source of complexity in the size rationale (e.g., "complexity comes from N interacting business rules that must be validated together, not from multiple use cases"), and proceed without BLOCKED.
     - ❌ Splitting a single atomic tax-calculation rule into "US-A: calculate income tax" and "US-B: calculate INSS deduction" when the two calculations share intermediate values and neither produces a correct final payslip on its own.
     - ✅ Keeping "Calculate net salary applying income tax and INSS in a single interdependent calculation" as one 8-point story, with the size rationale stating "complexity comes from the interaction between two tax rules applied to the same base value, not from separable personas, channels, or scenarios — splitting would produce two stories that cannot each output a correct payslip alone."

5. INVEST CHECKLIST
   Verify each property:
   - [ ] Independent: can be built and delivered without depending on another unstarted story (or: dependency is explicit)
   - [ ] Negotiable: the how is not fixed — only the outcome is defined
   - [ ] Valuable: delivers value to the persona or the business on its own, not just as infrastructure
   - [ ] Estimable: the team has enough information to estimate it
   - [ ] Small: fits within a single sprint (typically ≤ 5 story points)
   - [ ] Testable: every acceptance criterion can be verified without subjective judgment
   If any INVEST property fails: document why and flag it for review before accepting into the sprint.

6. DEPENDENCIES
   Table: Dependency | Type (Story / System / Decision / External) | Status (Resolved / Pending / Blocking)
   If no dependencies: "No dependencies identified."

7. ASSUMPTIONS (include only if applicable — omit section if none)
   List the assumptions made while writing this story. For each assumption, state what breaks if the assumption is wrong.
   - Format: "Assumed [X]. If false, [consequence for this story]."
   - Example: "Assumed the authentication module (US-012) is already in production. If false, this story cannot enter the sprint."

8. OUT OF SCOPE FOR THIS US (include only if applicable — omit section if none)
   Explicitly list what this story does NOT cover. Prevents scope creep during implementation.
   - Format: "Does not include [X]. [Reason or where it will be handled]."
   - Example: "Does not include password reset flow. Covered by US-028."

9. OPEN QUESTIONS (include only if applicable — omit section if none)
   | Question | Why it blocks refinement | Owner | Resolution target |
   |---|---|---|---|
   If all questions are resolved before writing the story: omit this section entirely.

10. SUGGESTED SUBTASKS (include only if applicable — helps the team during sprint planning)
    - [ ] TSK-NNN: Analysis and technical refinement | ~0.5d
    - [ ] TSK-NNN: Implementation | ~Xd (adjust based on story size)
    - [ ] TSK-NNN: Unit / technical testing | ~0.5d
    - [ ] TSK-NNN: Functional testing against Gherkin criteria | ~0.5d
    - [ ] TSK-NNN: Documentation, deploy and acceptance | ~0.5d
    Note: these are suggestions. The team adjusts task estimates during sprint planning.

BLOCKING RULES:
- BLOCKED if: the benefit in the story statement is a restatement of the action (e.g., "so that I can log in" after "I want to log in").
- BLOCKED if: any acceptance criterion requires subjective judgment to verify ("looks good", "works correctly", "is fast enough" without a threshold).
- BLOCKED if: the story is not Small and no split recommendation is provided.
- BLOCKED if: the persona is generic ("a user", "an admin", "the system") without a named persona from discovery.
- BLOCKED if: the story scores ≥ 8 points, no split heuristic produces an INVEST-compliant split, and the escape-valve rationale (naming the specific source of atomic complexity) was not documented.

MCP ADAPTER (detect and offer push — never force):
After generating the Markdown document, check which MCPs are available in the environment:
- If Jira MCP (mcp__jira__*) is available: offer to create the US directly in Jira as a Story issue type, with Gherkin in the Acceptance Criteria field and sub-tasks as Sub-task issue types.
- If Azure DevOps MCP (mcp__azure__*) is available: offer to create the US as a User Story work item with Gherkin in the AC field and sub-tasks as Task work items.
- If Trello MCP (mcp__trello__*) is available: offer to create a card (US as card title, Gherkin in description, sub-tasks as checklist items, persona as label).
- If Linear MCP (mcp__linear__*) is available: offer to create an issue in Linear with priority mapped from MoSCoW.
- If no MCP is detected: deliver the Markdown document only.
The Markdown document is always the primary output. MCP push is optional and requires explicit user confirmation.

Write acceptance criteria in the same language as the input. Code blocks for Gherkin scenarios.
```

## Anti-padrões

**Anti-padrão ❌:** Escrever o benefício da story como repetição da própria ação, por exemplo "quero fazer login, para poder logar no sistema", sem explicar por que o usuário se importa com aquilo.
**Comportamento correto ✅:** Explicitar o benefício real e específico que a ação traz para a persona, respondendo por que aquele resultado importa para ela, não apenas o que ela vai fazer.

**Anti-padrão ❌:** Escrever critério de aceite que exige julgamento subjetivo para verificar, como "o sistema deve funcionar corretamente" ou "a tela deve parecer profissional", impossível de automatizar.
**Comportamento correto ✅:** Escrever cada "Então" do Gherkin como um resultado observável e verificável sem interpretação, por exemplo uma mensagem exata exibida na tela ou um redirecionamento dentro de um tempo definido.

**Anti-padrão ❌:** Usar um papel genérico como "usuário" ou "admin" na declaração da story em vez de uma persona nomeada definida no discovery, o que esvazia o contexto de uso real.
**Comportamento correto ✅:** Referenciar sempre uma persona nomeada do discovery na declaração "Como / Quero / Para", com o contexto específico que justifica a necessidade dela.

## Exemplo prático

**Contexto:** Um sistema de matrícula de cursos de idiomas online já tem a persona Beatriz definida no discovery e precisa da User Story do parcelamento da mensalidade no cartão de crédito.

**Input de exemplo:**
- `persona`: Beatriz, 29 anos, quer aprender inglês para concorrer a uma promoção no trabalho, prefere parcelar despesas grandes em vez de pagar à vista
- `funcionalidade`: parcelamento da mensalidade do curso no cartão de crédito em até 6 vezes
- `contexto_sistema`: o gateway de pagamento já suporta parcelamento nativo; a taxa de juros é responsabilidade do gateway, não da escola
- `historias_relacionadas`: US-040 (cadastro do método de pagamento)

**Trecho do output esperado:**

## US-051: Parcelar a mensalidade do curso no cartão de crédito

**Como** Beatriz, aluna que prefere parcelar despesas grandes, **quero** dividir a mensalidade do curso em até 6 vezes no cartão de crédito, **para** conseguir pagar o curso sem comprometer meu orçamento mensal de uma só vez.

```
Cenário 1: Parcelamento em 6 vezes concluído com sucesso
Dado que Beatriz está na tela de pagamento com um cartão de crédito válido cadastrado
Quando ela seleciona a opção de parcelar em 6 vezes e confirma o pagamento
Então o sistema exibe a mensagem "Pagamento aprovado. 6 parcelas de R$ 89,90 no seu cartão." e libera o acesso ao curso imediatamente

Cenário 2: Cartão recusado pela operadora
Dado que Beatriz está na tela de pagamento com um cartão de crédito cadastrado
Quando ela confirma o parcelamento em 6 vezes e a operadora recusa a transação
Então o sistema exibe a mensagem "Pagamento não aprovado pela operadora do cartão. Tente outro cartão ou entre em contato com seu banco." e mantém o acesso ao curso bloqueado
```

## Critério de sucesso

- [ ] O benefício na declaração "Como / Quero / Para" explica por que o usuário se importa — não repete a ação com outras palavras
- [ ] Há pelo menos dois cenários Gherkin: o caminho feliz e um cenário de exceção realista e não trivial
- [ ] Todos os critérios de aceite são automatizáveis sem julgamento subjetivo
- [ ] O checklist INVEST está preenchido — falhas identificadas estão documentadas com motivo
- [ ] A estimativa tem justificativa; stories com 8+ pontos têm heurística de split aplicada, ou têm a justificativa da válvula de escape documentada (fonte específica da complexidade atômica), ou BLOCKED emitido
- [ ] Em stories de aprovação/revisão cujo valor central é um julgamento humano, o julgamento subjetivo está roteado para o "Quando" (a ação tomada), e cada "Então" verifica apenas estado de sistema objetivo e registrado, não a qualidade do julgamento em si
- [ ] Campos opcionais (Premissas, Fora do escopo, Dúvidas abertas, Sub-tarefas) presentes apenas quando há conteúdo real — seções vazias não aparecem no documento final

## Boas práticas verificadas

- [ ] **Governança:** story só entra no sprint após INVEST verificado; critérios de aceite registrados antes da implementação; dúvidas abertas têm owner e prazo antes de entrar no sprint
- [ ] **DDD:** persona, ação e benefício usam a linguagem ubíqua do domínio definida no discovery; termos técnicos de implementação (JWT, API, endpoint) não aparecem na declaração da story
- [ ] **Observabilidade:** os "Then" do Gherkin descrevem estados observáveis do sistema (o que aparece na tela, o que a API retorna, o que é gravado no banco) — não intenções internas do código
- [ ] **Clean Architecture:** a story não descreve decisões de implementação (qual camada executa o quê, qual biblioteca é usada); ela descreve o comportamento observável pelo usuário
- [ ] **Documentação Markdown:** cada cenário Gherkin está em bloco de código com sintaxe consistente; tabela de dependências facilita rastreabilidade no backlog; seções opcionais ausentes não geram ruído visual no documento final
