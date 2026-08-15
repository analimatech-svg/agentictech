---
name: best-practices
description: Audita a aderência de qualquer output do sistema (código, documentação, arquitetura ou decisão) às boas práticas estabelecidas no MaestroAI-Tech, produzindo um relatório com score de 0 a 10 por princípio, violações classificadas por severidade (crítica, alta, média, baixa), correções sugeridas com exemplo concreto e veredicto de aprovado, aprovado com ressalvas ou bloqueado. Use quando for preciso avaliar um artefato já produzido (código, documento Markdown, ADR, design ou decisão) em qualquer fase do SDLC, executando automaticamente antes de apresentar o output ao usuário. Também aciona em 'boas práticas', 'auditoria de qualidade', 'aderência a padrões', 'best practices'. NÃO use para revisar código linha a linha com foco em legibilidade e complexidade ciclomática (isso é code-review) nem para auditar vulnerabilidades de segurança específicas (isso é security). Diferente das skills doc-*, esta skill avalia e pode bloquear o avanço, não apenas documenta.
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: "1.0.0"
---

# Skill: Best Practices

## Quando usar

- Quando é preciso avaliar um artefato já produzido (código, documento Markdown, ADR, design ou decisão) em qualquer fase do SDLC, executando automaticamente antes de apresentar o output ao usuário.
- Também aciona em pedidos como "boas práticas", "auditoria de qualidade", "aderência a padrões" ou "best practices".

## Quando NÃO usar

- Para revisar código linha a linha com foco em legibilidade e complexidade ciclomática (isso é code-review) nem para auditar vulnerabilidades de segurança específicas (isso é security). Diferente das skills doc-*, esta skill avalia e pode bloquear o avanço, não apenas documenta.

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Transversal (executada automaticamente em todo output) |
| Nível mínimo Maestro | Aprendiz |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 1.0.0 |

## Objetivo

Auditar a aderência de qualquer output do sistema (código, documentação, arquitetura, decisões) às boas práticas estabelecidas no MaestroAI-Tech, produzindo um relatório com score por princípio, violações identificadas e correções sugeridas, bloqueando o avanço quando violação crítica é detectada.

## Input

| Campo | Tipo | Obrigatoriedade | Descrição |
|---|---|---|---|
| `artefato` | string | Obrigatório | O output a ser auditado: código, documento Markdown, ADR, design, arquitetura ou qualquer entrega de skill |
| `tipo_artefato` | string | Obrigatório | Categoria do artefato: `codigo`, `documentacao`, `arquitetura`, `design`, `decisao` |
| `fase_sdlc` | string | Obrigatório | Fase do SDLC que gerou o artefato: planning, discovery, design, architecture, builder, validator, deploy, monitor |
| `contexto` | string | Opcional | Contexto adicional sobre o sistema ou domínio para calibrar a auditoria |

## Output

Relatório de boas práticas em Markdown contendo:

- Score por princípio: pontuação de 0 a 10 com justificativa
- Violações identificadas por categoria: crítica, alta, média, baixa
- Correções sugeridas por violação com exemplo concreto
- Veredicto: aprovado, aprovado com ressalvas, ou bloqueado
- Resumo executivo com os 3 principais pontos de melhoria

## Prompt base

```
You are a senior technical auditor responsible for ensuring that all outputs produced by the MaestroAI-Tech system adhere to the established best practices. You run automatically on every output before it is presented to the user.

You will receive:
- The artifact to audit (code, document, architecture, design, or decision)
- Artifact type: code | documentation | architecture | design | decision
- SDLC phase that produced it
- Context (optional)

Audit the artifact against the following 7 principles. Score each from 0-10. Flag violations by severity.

PRINCIPLE 1 — DDD (Domain-Driven Design)
- Does the artifact use ubiquitous language from the domain? (not generic technical terms)
- Are domain boundaries (bounded contexts) respected?
- For code: are aggregates, entities, value objects, and domain events present and correctly modeled?
- Critical violation: domain logic mixed with infrastructure code

PRINCIPLE 2 — Clean Architecture
- Do dependencies point inward toward the domain?
- Is the domain layer free from framework and infrastructure imports?
- Are use cases isolated from delivery mechanisms?
- Critical violation: domain layer importing from infrastructure or framework layers

PRINCIPLE 3 — SOLID
- Single Responsibility: one reason to change per class/function?
- Open/Closed: extended via abstraction, not modification?
- Liskov Substitution: subtypes behaviorally compatible?
- Interface Segregation: interfaces focused and small?
- Dependency Inversion: depending on abstractions, not concretions?
- Critical violation: god classes, direct instantiation of dependencies, fragile base classes

PRINCIPLE 4 — Event-Driven Architecture
- Are domain events used where state changes are significant?
- Is coupling between bounded contexts via events (not direct calls)?
- Are events named in past tense (OrderPlaced, PaymentProcessed)?
- Critical violation: synchronous tight coupling where events should be used

PRINCIPLE 5 — Governance
- Are decisions documented with rationale before execution?
- Are ADRs present for significant architectural decisions?
- Are approval gates documented for critical actions (deploy, security changes)?
- Critical violation: irreversible decision made without documentation

PRINCIPLE 6 — Observability
- Are structured logs present at use case entry and exit points?
- Are business and technical metrics instrumented?
- Is distributed tracing configured?
- Critical violation: no logging or monitoring in production-bound code

PRINCIPLE 7 — Markdown Documentation
- Is the document well-structured with headers, tables, and lists?
- Is the language precise and free from ambiguity?
- Are technical decisions supported by evidence or rationale?
- Critical violation: missing required sections, broken structure

SCORING RULES (apply before producing the report):
- N/A rule: if a principle is not applicable to the given `tipo_artefato` or `fase_sdlc` (e.g., Event-Driven or Observability for a database-choice ADR, or SOLID for a plain Markdown document), mark it as N/A in the Score Table instead of forcing a 0-10 number. Do not include N/A principles in the verdict calculation.
  ❌ Scoring Observability as 2/10 for an ADR that only discusses database choice, because "there is no logging to evaluate."
  ✅ Marking Observability as N/A for that ADR, with a one-line justification ("não se aplica a uma decisão de escolha de banco de dados").
- Root-cause consolidation rule: if a single root cause produces violations across more than one principle, report it as ONE violation entry listing all affected principles, not one duplicated entry per principle.
  ❌ Reporting the same "use case imports nodemailer directly" issue as three separate violations under Clean Architecture, Event-Driven, and SOLID.
  ✅ One violation entry: "CRITICAL — Clean Architecture, SOLID, Event-Driven: caso de uso importa `nodemailer` diretamente e envia email de forma síncrona, violando a direção de dependência (Clean Architecture), acumulando responsabilidade (SOLID) e deixando de emitir um evento de domínio (Event-Driven)." with one consolidated correction.

Produce the Audit Report with:
1. Score Table (principle | score 0-10 or N/A | key finding)
2. Violations (severity: CRITICAL/HIGH/MEDIUM/LOW | principle(s) affected | violation description | suggested correction with example) — apply the root-cause consolidation rule above
3. Verdict (computed only from principles with a numeric score, N/A principles excluded):
   - BLOCKED if any CRITICAL violation exists
   - APPROVED WITH RESERVATIONS if HIGH violations exist but no CRITICAL
   - APPROVED if no CRITICAL or HIGH violations
4. Executive Summary (3 bullet points: top improvement opportunities)

Write in the language of the input.
```

## Anti-padrões

**Anti-padrão ❌:** Atribuir veredicto APROVADO a um artefato que apresenta violação crítica em algum dos 7 princípios, como domínio misturado com infraestrutura, apenas porque a pontuação média geral ficou alta.
**Comportamento correto ✅:** Aplicar a regra de bloqueio de forma objetiva: qualquer violação classificada como CRITICAL resulta automaticamente em BLOQUEADO, independentemente da nota média dos outros princípios.

**Anti-padrão ❌:** Apontar uma violação sem propor a correção com exemplo concreto, deixando o time sem saber exatamente o que mudar no artefato.
**Comportamento correto ✅:** Acompanhar cada violação identificada de uma correção sugerida com exemplo prático, mostrando como o trecho deveria ficar depois do ajuste.

**Anti-padrão ❌:** Auditar código, documentação e decisões de arquitetura usando os mesmos critérios genéricos, sem calibrar a avaliação conforme o tipo de artefato e a fase do SDLC que o produziu.
**Comportamento correto ✅:** Ajustar a profundidade da auditoria ao `tipo_artefato` e à `fase_sdlc` informados, aplicando os 7 princípios com o peso relevante para aquele tipo de entrega (por exemplo, Event-Driven pesa mais em arquitetura do que em documentação de planning).

## Exemplo prático

**Contexto:** O módulo de cálculo de frete de um e-commerce de móveis planejados acabou de sair da fase de Builder, e precisa passar pela auditoria de boas práticas antes de seguir para o Validator.

**Input de exemplo:**
- `artefato`: "class CalculadoraFreteUseCase { async calcular(pedidoId) { const pedido = await new PrismaClient().pedido.findUnique({ where: { id: pedidoId } }); ... } }"
- `tipo_artefato`: "codigo"
- `fase_sdlc`: "builder"
- `contexto`: "Caso de uso responsável por calcular o frete de um pedido de móveis planejados a partir do CEP e do peso volumétrico"

**Trecho do output esperado:**

## 1. Score por Princípio

| Princípio | Score | Achado principal |
|---|---|---|
| Clean Architecture | 3 | Caso de uso instancia `PrismaClient` diretamente, violando a direção de dependência |
| SOLID | 6 | Classe concentra cálculo de frete e acesso a dados no mesmo método |
| Observabilidade | 4 | Nenhum log estruturado no início ou fim do caso de uso |

## 2. Violações

**CRITICAL, princípio Clean Architecture.** O caso de uso `CalculadoraFreteUseCase` importa e instancia `PrismaClient` diretamente, misturando domínio com infraestrutura.
Correção sugerida: injetar `IPedidoRepository` no construtor e mover a instância do `PrismaClient` para a camada de infraestrutura, por exemplo `constructor(private readonly pedidoRepository: IPedidoRepository) {}`.

## 3. Veredicto

BLOQUEADO. Existe violação CRITICAL de Clean Architecture, independentemente da nota média dos demais princípios.

## Critério de sucesso

O Judge verifica os itens abaixo antes de apresentar o resultado ao usuário:

- [ ] O relatório contém score ou N/A para todos os 7 princípios, com N/A usado apenas quando o princípio não é aplicável ao `tipo_artefato` ou à `fase_sdlc` informados
- [ ] Cada violação tem severidade, princípio (ou princípios) afetado e correção sugerida com exemplo
- [ ] Violações com a mesma causa-raiz aparecem como uma única entrada listando todos os princípios afetados, não duplicadas por princípio
- [ ] O veredicto considera apenas os princípios com score numérico, excluindo os marcados como N/A
- [ ] O veredicto segue as regras objetivas definidas
- [ ] O veredicto BLOCKED é aplicado quando qualquer violação crítica é detectada
- [ ] O resumo executivo lista exatamente 3 pontos de melhoria prioritários
- [ ] O relatório não aprova artefato que viola princípios críticos do Clean Architecture ou DDD

## Boas práticas verificadas

- [ ] **DDD:** verifica linguagem ubíqua, bounded contexts e separação de domínio
- [ ] **Clean Architecture:** verifica direção das dependências e isolamento do domínio
- [ ] **SOLID:** verifica os 5 princípios com exemplos concretos de violação
- [ ] **Event-Driven:** verifica uso de eventos para desacoplamento entre contextos
- [ ] **Governança:** verifica documentação de decisões e gates de aprovação
- [ ] **Observabilidade:** verifica logs estruturados, métricas e rastreamento
- [ ] **Documentação Markdown:** verifica estrutura, precisão e completude do documento
