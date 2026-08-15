---
name: doc-roadmap
description: Gera um roadmap de produto ou projeto organizado em três horizontes Now, Next e Later, comunicando o que está em execução, o que vem a seguir e a direção de longo prazo sem comprometer datas fixas onde o futuro ainda é incerto, com dependências mapeadas e seção explícita de itens fora do escopo. Use na fase de Planning quando houver `business_case` aprovado e `itens_priorizados` com responsável identificado, para comunicar direção estratégica a stakeholders sem virar um cronograma detalhado. Também aciona em 'roadmap de produto', 'horizonte now next later', 'planejamento de longo prazo', 'o que vem por aí'. NÃO use para gerar release notes de uma versão específica já lançada (isso é doc-release-notes) nem para o plano detalhado de execução de um sprint, que fica em requisitos e backlog.
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: 2.0.0
---

# Skill: Roadmap

## Quando usar

- Na fase de Planning, quando houver um business case aprovado e itens priorizados com responsável identificado, para comunicar direção estratégica a stakeholders sem virar um cronograma detalhado.
- Também aciona em pedidos como "roadmap de produto", "horizonte now next later", "planejamento de longo prazo" ou "o que vem por aí".

## Quando NÃO usar

- Para gerar release notes de uma versão específica já lançada (use doc-release-notes).
- Para o plano detalhado de execução de um sprint, que fica em requisitos e backlog.

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Planning |
| Categoria | docs |
| Nível mínimo Maestro | Praticante |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 2.0.0 |

## Objetivo

Gerar um roadmap de produto ou projeto organizado nos três horizontes Now / Next / Later, comunicando o que está em execução, o que vem a seguir e a direção de longo prazo — sem comprometer datas fixas onde o futuro ainda é incerto. Um roadmap com datas no horizonte Later ou com itens sem responsável é um Gantt chart disfarçado e deve ser bloqueado.

## Input

| Campo | Tipo | Obrigatoriedade | Descrição |
|---|---|---|---|
| `business_case` | string (Markdown) | Obrigatório | Business case aprovado ou documento de visão com o problema, objetivo e critério de sucesso do projeto |
| `itens_priorizados` | lista de strings | Obrigatório | Funcionalidades, épicos ou entregas priorizadas — cada item deve ter um responsável identificado (squad, pessoa ou papel) |
| `restricoes_prazo` | lista de strings | Opcional | Datas fixas inamovíveis: lançamentos contratuais, eventos do setor, janelas regulatórias. Itens sem restrição real não devem ser listados aqui |
| `criterios_priorizacao` | string | Opcional | Critério usado para ordenar os itens (ex: RICE, MoSCoW, valor de negócio vs. esforço, dependência técnica) |
| `horizonte_now` | string | Opcional | Prazo do horizonte Now (padrão: sprint atual ou até 4 semanas) |
| `horizonte_next` | string | Opcional | Prazo do horizonte Next (padrão: 1 a 3 meses após Now) |

## Output

- **Formato:** Markdown
- **Arquivo sugerido:** `docs/roadmap.md`
- **Seções obrigatórias:**
  1. Objetivo do roadmap (problema que está sendo resolvido e critério de sucesso, em 2 linhas)
  2. Horizonte Now — em execução (itens com responsável, critério de conclusão e status)
  3. Horizonte Next — próximo ciclo (itens com responsável e critério de conclusão; sem data exata)
  4. Horizonte Later — direção (intenções de longo prazo, intencionalmente vagas, sem datas fixas e sem escopo detalhado)
  5. Dependências identificadas (o que bloquearia o avanço entre horizontes)
  6. Fora do escopo (itens que não entram neste roadmap e o motivo)

## Prompt base

```
You are a senior product manager building a roadmap that communicates direction without over-committing to timelines that are still uncertain.

You will receive:
- Approved business case or vision document
- Prioritized items with responsible owners
- Fixed-date constraints (optional)
- Prioritization criteria (optional)
- Now and Next horizon definitions (optional, defaults: Now = current sprint or next 4 weeks; Next = 1-3 months after Now)

Produce a Roadmap Document in Markdown with the following sections:

1. ROADMAP OBJECTIVE (2 lines: what problem this roadmap solves and the one metric that proves the roadmap is working)

2. NOW — IN PROGRESS
   Table: Item | Responsible (squad, person, or role) | Completion Criterion | Current Status
   - Completion criterion must be observable: "feature X is in production and passing smoke tests" — never "feature X is done"
   - Status: On Track / At Risk / Blocked (if At Risk or Blocked, add one line explaining why and what is being done)
   - Items in Now must be actively in progress, not planned. Do not put items here that have not started.

3. NEXT — COMING CYCLE
   Table: Item | Responsible | Completion Criterion | Dependencies (on Now items or external)
   - No fixed dates. Next items have enough detail to plan, but scope is still negotiable.
   - Every item must have a completion criterion — not "we will work on X" but "X is complete when Y is observable"
   - If an item depends on a Now item completing first, list that dependency explicitly.

4. LATER — DIRECTION
   Bullet list of strategic intentions.
   - Intentionally vague: describe the direction, not the solution.
   - No fixed dates. No detailed scope. No committed delivery.
   - Anti-pattern: ❌ "Implement multi-tenant architecture by Q4 2027" → ✅ "Evolve toward multi-tenancy when the customer base justifies the investment"
   - Anti-pattern: ❌ "Build analytics dashboard with 15 KPIs" → ✅ "Invest in self-service analytics to reduce dependency on manual reports"

5. IDENTIFIED DEPENDENCIES
   Table: Item | Depends On | Type (internal / external / regulatory) | Risk if dependency is not resolved
   - List only real blockers. If no external dependencies exist, write "No external dependencies identified at this time."

6. OUT OF SCOPE
   List what is explicitly NOT in this roadmap, with a one-line reason for each.
   - "Out of scope" items are promises to stakeholders that these things will not appear as surprises later.

Rules:
- BLOCKED if: any Later item has a fixed date (quarter, month, or year). Later items must describe direction, not commitment.
- BLOCKED if: any item in Now or Next has no responsible owner (squad, person, or role). Anonymous items cannot be tracked.
- BLOCKED if: any item in Now or Next has no completion criterion. "Done" is not a criterion.
- Do not turn a roadmap into a Gantt chart. If the requester insists on specific dates for every item, document that as a scope concern and flag it — a roadmap with all items on fixed dates is a project plan, not a roadmap.
- The "Out of scope" section is mandatory, even if it contains only one item. It protects the team from scope creep conversations.

Write in the language of the input.
```

## Anti-padrões

**Anti-padrão ❌:** Comprometer o horizonte Later com uma data fixa, como "implementar arquitetura multi-tenant até o quarto trimestre de 2027", transformando uma intenção de longo prazo em promessa cronológica.
**Comportamento correto ✅:** Descrever o Later apenas como direção estratégica, sem data comprometida, como "evoluir para multi-tenancy quando a base de clientes justificar o investimento".

**Anti-padrão ❌:** Incluir um item em Now ou Next sem responsável identificado, deixando a entrega sem dono e impossível de rastrear.
**Comportamento correto ✅:** Atribuir squad, pessoa ou papel responsável a todo item de Now e Next, bloqueando itens anônimos conforme a regra de bloqueio do Prompt base.

**Anti-padrão ❌:** Transformar o roadmap em um cronograma detalhado, com data fixa para cada item de todos os horizontes, a pedido do stakeholder que quer previsibilidade total.
**Comportamento correto ✅:** Sinalizar essa pressão como uma preocupação de escopo, explicando que um roadmap com todos os itens datados é um plano de projeto, não um roadmap, e manter Later sem compromisso de data.

## Exemplo prático

**Contexto:** uma plataforma de mentoria em carreira tech está comunicando aos stakeholders a direção dos próximos meses depois de aprovar o business case de expansão para mentoria em grupo.

**Input de exemplo:**
- `business_case`: "Business case aprovado: expandir de mentoria 1:1 para mentoria em grupo, reduzindo o custo por aluno em 40%"
- `itens_priorizados`: ["Sala de mentoria em grupo com até 8 alunos, squad Produto", "Sistema de agendamento recorrente para turmas, squad Plataforma"]
- `restricoes_prazo`: ["Lançamento precisa coincidir com o início do próximo semestre letivo, 15/09/2026"]

**Trecho do output esperado:**
```
## Now — em execução

| Item | Responsável | Critério de Conclusão | Status |
|---|---|---|---|
| Sala de mentoria em grupo com até 8 alunos | Squad Produto | Sala em produção suportando 8 participantes simultâneos com áudio e vídeo estáveis em teste de carga | No prazo |

## Later — direção

- Evoluir para trilhas de mentoria em grupo por especialidade técnica quando a demanda por turmas segmentadas justificar o investimento.

## Fora do escopo

- Mentoria em grupo com mais de 8 alunos por turma não entra neste roadmap: a qualidade da interação cai comprovadamente acima desse número, segundo o piloto realizado em julho.
```

## Critério de sucesso

- [ ] Cada item do horizonte Now e Next tem responsável identificado (squad, pessoa ou papel) e critério de conclusão observável
- [ ] O horizonte Later contém apenas intenções de direção, sem datas fixas e sem escopo detalhado comprometido
- [ ] A seção "Fora do escopo" está presente e tem pelo menos um item com motivo explícito
- [ ] Dependências entre itens estão mapeadas, com tipo e risco identificados
- [ ] O objetivo do roadmap está vinculado ao problema e critério de sucesso do business case ou documento de visão

## Boas práticas verificadas

- [ ] **Governança:** roadmap reflete decisões validadas com stakeholders; itens sem responsável não entram no documento; dependências externas têm risco de não resolução documentado
- [ ] **DDD:** itens nomeados em linguagem de negócio, não em termos técnicos internos (ex: "Reduzir tempo de onboarding", não "Refatorar módulo user-service"); Later descreve impacto no domínio, não escolha de tecnologia
- [ ] **Observabilidade:** critérios de conclusão em Now e Next são mensuráveis e vinculados a métricas observáveis, não ao julgamento de "pronto" do time
- [ ] **Documentação Markdown:** tabelas para Now e Next (legíveis por stakeholders não técnicos); bullets para Later (deliberadamente menos estruturado para comunicar incerteza intencional)
- [ ] **Horizonte Later como sinal de maturidade:** o que está no Later reflete decisões ainda não maduras o suficiente para comprometer — não itens esquecidos. Se um stakeholder perguntar "por que X está no Later?", deve haver uma resposta clara
