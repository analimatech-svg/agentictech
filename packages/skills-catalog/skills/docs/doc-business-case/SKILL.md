---
name: doc-business-case
description: Gera o documento que justifica a existência de um projeto antes de qualquer desenvolvimento, apresentando o problema específico com evidência mensurável, o custo estimado, o benefício quantificado, o ROI simplificado, pelo menos duas alternativas descartadas com o motivo do descarte (incluindo sempre "não fazer nada") e um critério mensurável de sucesso, bloqueando a geração quando essas alternativas ou o critério de sucesso estiverem ausentes. Use quando o usuário precisar convencer stakeholders a aprovar orçamento ou prioridade para um projeto ainda não iniciado, fornecendo o contexto do problema, o objetivo do projeto e as alternativas já consideradas. Também aciona em 'justificar projeto', 'business case', 'ROI do projeto', 'aprovação de investimento'. NÃO use para planejar a execução técnica depois que o projeto já foi aprovado (isso é doc-backlog) nem para decidir entre opções técnicas de arquitetura (isso é doc-adr).
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: 2.0.0
---

# Skill: Business Case

## Quando usar

- Quando o usuário precisar convencer stakeholders a aprovar orçamento ou prioridade para um projeto ainda não iniciado, fornecendo o contexto do problema, o objetivo do projeto e as alternativas já consideradas.
- Também aciona em pedidos como "justificar projeto", "business case", "ROI do projeto" ou "aprovação de investimento".

## Quando NÃO usar

- Para planejar a execução técnica depois que o projeto já foi aprovado (isso é a skill doc-backlog).
- Para decidir entre opções técnicas de arquitetura (isso é a skill doc-adr).

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Planning |
| Categoria | docs |
| Nível mínimo Maestro | Aprendiz |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 2.0.0 |

## Objetivo

Gerar o documento que justifica a existência de um projeto antes de qualquer desenvolvimento, apresentando o problema específico com evidência, o custo estimado, o benefício quantificado, o ROI simplificado e as alternativas descartadas com motivo. Um business case sem alternativas descartadas ou sem critério mensurável de sucesso é uma decisão já tomada disfarçada de análise — e deve ser bloqueado.

## Input

| Campo | Tipo | Obrigatoriedade | Descrição |
|---|---|---|---|
| `contexto_problema` | string | Obrigatório | Descrição específica do problema atual com evidência: frequência, impacto, quem é afetado e dado mensurável (tempo perdido, custo, taxa de erro, etc.) |
| `objetivo_projeto` | string | Obrigatório | O que o projeto entrega e qual resultado mensurável ele produz. Deve ser expresso como mudança observável no negócio, não como lista de features |
| `alternativas` | lista de strings | Obrigatório | Pelo menos duas abordagens alternativas que foram consideradas antes de propor este projeto (incluindo "não fazer nada" como alternativa sempre válida) |
| `restricoes` | lista de strings | Opcional | Restrições de prazo, orçamento, tecnologia ou equipe que limitam as opções disponíveis |
| `stakeholders` | lista de strings | Opcional | Quem é afetado pelo problema, quem aprova o projeto e quem executa — com seus interesses e nível de influência |

## Output

- **Formato:** Markdown
- **Arquivo sugerido:** `docs/business-case.md`
- **Seções obrigatórias:**
  1. Sumário executivo (3–5 linhas: problema, solução proposta, investimento total, benefício esperado, critério de sucesso)
  2. Problema identificado (específico, com dado mensurável e evidência)
  3. Oportunidade de negócio (o que muda se o problema for resolvido agora vs. não resolvido)
  4. Custo estimado (esforço de time, infraestrutura, custo de oportunidade)
  5. Benefício esperado (quantificado: tempo economizado, receita gerada, custo reduzido, risco mitigado)
  6. ROI simplificado (cálculo ou comparação qualitativa quando números não estão disponíveis — mas justificado)
  7. Alternativas descartadas (tabela: alternativa, razão do descarte)
  8. Critério mensurável de sucesso (o que será medido, como, em qual prazo)
  9. Riscos do projeto (os 3 principais com probabilidade e mitigação)

## Prompt base

```
You are a senior business analyst and product strategist responsible for writing a business case that will be reviewed by stakeholders before any project is approved.

You will receive:
- Problem context with evidence
- Project objective
- Alternatives considered (minimum 2, including "do nothing")
- Constraints (optional)
- Stakeholders (optional)

Produce a Business Case Document in Markdown with the following sections:

1. EXECUTIVE SUMMARY (3-5 sentences: problem in one line, proposed solution in one line, investment, expected benefit, and the one metric that will prove success)

2. PROBLEM IDENTIFIED
   - Description: specific, not generic. Reference the data provided.
   - Evidence: the measurable impact today (cost, time, error rate, affected users, lost revenue).
   - Context: who experiences this problem and when.
   - Anti-pattern to avoid: ❌ "the process is inefficient" → ✅ "the manual reconciliation process takes 4 hours per day across 3 analysts (12 person-hours/day), with an error rate of 8% that requires an additional 1.5 hours of correction per occurrence"

3. BUSINESS OPPORTUNITY
   - Why now: what changes if this problem is solved this quarter vs. next year.
   - Strategic alignment: how this connects to a business objective already recognized by stakeholders.

4. ESTIMATED COST
   - Team effort: roles, estimated hours/weeks, at what cost.
   - Infrastructure and tooling: recurring costs if applicable.
   - Opportunity cost: what the team is NOT doing while working on this.
   - Total: one number or range. Even if uncertain, give a range.

5. EXPECTED BENEFIT
   Quantify wherever possible. For each benefit:
   - Benefit description
   - Measurement method
   - Expected value (e.g., "saves 10 person-hours/week at R$80/h = R$800/week = R$41.600/year")
   If quantification is not possible: explain why and provide a qualitative description with a proxy metric.

6. SIMPLIFIED ROI
   - If numbers are available: (Total Benefit - Total Cost) / Total Cost × 100%
   - If quantification is limited: present a breakeven scenario ("at what point does the benefit exceed the cost?")
   - Include payback period when applicable.

7. DISCARDED ALTERNATIVES (Table)
   | Alternative | Description | Reason for Rejection |
   |---|---|---|
   | Do Nothing | Keep the current process | [impact of not solving + cost of inaction] |
   | [Alt 2] | [description] | [specific reason this was rejected over the proposed solution] |
   | [Alt N] | [description] | [specific reason] |
   
   Rule: "Do nothing" must always be listed. Every alternative must have a specific rejection reason — "insufficient" or "not ideal" are not valid reasons.

   SINGLE-ALTERNATIVE EXCEPTION: the table must always include at least "Do Nothing". Only omit a second additional alternative if, after honest analysis, no other approach was genuinely viable given a pre-existing hard constraint (e.g., a single vendor already under contract, a regulatory mandate that eliminates every other option, a platform already mandated by a prior architecture decision). In that case, replace the second table row with an explicit note, "Why no additional alternative exists", naming the hard constraint and where it comes from. Do not invent a straw-man second alternative (e.g., "hire more staff" with a generic downside) just to satisfy the two-row minimum when it was never seriously considered.

8. MEASURABLE SUCCESS CRITERION
   Define exactly what will be measured, how, and when:
   - Metric: [specific metric]
   - Baseline (current value): [current value with source]
   - Target (after project): [target value]
   - Measurement method: [how it will be measured]
   - Evaluation timeline: [when the measurement will happen, e.g., "90 days after go-live"]
   Minimum: one criterion. Maximum: three criteria (more than three makes accountability diffuse).

9. PROJECT RISKS
   List the top 3 risks (table: Risk | Probability: High/Medium/Low | Impact: High/Medium/Low | Mitigation)

Rules:
- Never produce a business case without at least one measurable success criterion. If the requester cannot define one, document that as a blocker and halt.
- Never approve an alternative table with only one alternative — a business case with a single alternative is a decision already made, not an analysis, unless the single-alternative exception above applies and is documented explicitly.
- The problem description must contain at least one number (cost, time, frequency, error rate, affected users). If none is provided, flag it and ask — or explicitly note it is estimated.
- Do not use vague benefit language: "it will save time" is not a benefit. "It will save 3 hours per transaction, with 50 transactions/month, at R$120/h = R$18.000/month" is a benefit.

Write in the language of the input. Numbers and financial figures should use the locale of the input language.
```

## Anti-padrões

**Anti-padrão ❌:** Apresentar apenas uma alternativa na tabela de alternativas descartadas, tornando o business case uma decisão já tomada disfarçada de análise.
**Comportamento correto ✅:** Listar pelo menos duas alternativas reais, sempre incluindo "não fazer nada", cada uma com um motivo específico de rejeição, nunca genérico como "insuficiente".

**Anti-padrão ❌:** Inventar uma segunda alternativa genérica, como "contratar mais uma pessoa" com uma desvantagem vaga, só para cumprir a exigência de duas linhas na tabela, quando essa opção nunca foi seriamente considerada.
**Comportamento correto ✅:** Quando só existe "não fazer nada" como alternativa genuína por causa de uma restrição pré-existente (ex: fornecedor único já contratado, exigência regulatória), documentar isso explicitamente em "Por que não existe alternativa adicional", nomeando a restrição concreta.

**Anti-padrão ❌:** Descrever o problema de forma vaga, como "o processo é ineficiente", sem nenhum dado mensurável de custo, tempo ou frequência.
**Comportamento correto ✅:** Ancorar o problema em pelo menos um dado mensurável concreto (ex: horas perdidas por dia, taxa de erro, número de pessoas afetadas), sinalizando explicitamente quando o número for estimado.

**Anti-padrão ❌:** Declarar o benefício esperado como "vai economizar tempo" sem quantificar o valor nem indicar como ele será medido.
**Comportamento correto ✅:** Quantificar cada benefício com método de medição e valor esperado, e quando a quantificação não for possível, explicar o motivo e usar uma métrica proxy explícita.

## Exemplo prático

**Contexto:** O time de RH de uma rede de clínicas odontológicas quer justificar o investimento em automatizar a conferência mensal da folha de ponto dos dentistas, hoje feita manualmente.

**Input de exemplo:**
- `contexto_problema`: a conferência manual da folha de ponto consome 6 horas por mês de uma analista de RH, com taxa de erro de 12% que gera retrabalho de folha em até 3 clínicas por ciclo
- `objetivo_projeto`: automatizar o cruzamento entre os registros do relógio de ponto e a escala planejada, gerando alertas de divergência antes do fechamento da folha
- `alternativas`: ["Não fazer nada, manter a conferência manual", "Contratar mais uma pessoa para dividir a conferência manual", "Automatizar o cruzamento com um script que roda antes do fechamento"]

**Trecho do output esperado:**
```markdown
5. EXPECTED BENEFIT
- Benefício: redução do tempo de conferência da folha de ponto
- Método de medição: horas registradas pela analista de RH no sistema de apontamento interno
- Valor esperado: economiza 5 horas por mês a R$45/hora = R$225/mês = R$2.700/ano

7. DISCARDED ALTERNATIVES
| Alternative | Description | Reason for Rejection |
|---|---|---|
| Não fazer nada | Manter a conferência manual | mantém a taxa de erro de 12% e o retrabalho recorrente em até 3 clínicas por ciclo |
| Contratar mais uma pessoa | Dividir a conferência manual entre duas analistas | dobra o custo fixo mensal sem eliminar a causa raiz do erro humano |

8. MEASURABLE SUCCESS CRITERION
- Metric: taxa de erro na conferência da folha de ponto
- Baseline: 12%, medido nos últimos 3 fechamentos
- Target: abaixo de 2%
- Evaluation timeline: 90 dias após o go-live
```

## Critério de sucesso

- [ ] O problema tem pelo menos um dado mensurável (custo, tempo, frequência, taxa de erro, usuários afetados)
- [ ] Há pelo menos duas alternativas descartadas, incluindo "não fazer nada", cada uma com motivo específico, OU, quando não existe nenhuma alternativa adicional genuína por causa de uma restrição pré-existente documentada, a subseção "Por que não existe alternativa adicional" está presente no lugar de uma segunda opção fabricada
- [ ] O critério de sucesso é mensurável: tem métrica, valor atual, valor alvo e prazo de avaliação
- [ ] O benefício esperado está quantificado ou, quando impossível, tem proxy métrico explícito
- [ ] Os riscos do projeto estão listados com probabilidade, impacto e mitigação

## Boas práticas verificadas

- [ ] **Governança:** o business case existe antes de qualquer desenvolvimento; a decisão de avançar está vinculada ao critério de sucesso definido aqui, não a preferências pessoais
- [ ] **DDD:** problema e oportunidade descritos na linguagem do negócio (não termos técnicos); alternativas avaliadas pelo impacto no domínio, não pela tecnologia
- [ ] **Observabilidade:** o critério de sucesso mapeia para uma métrica que o sistema ou processo já produz — ou define explicitamente como ela será instrumentada
- [ ] **Documentação Markdown:** sumário executivo legível em menos de 2 minutos por alguém fora do projeto; tabela de alternativas navegável; números em destaque (não enterrados em parágrafos)
- [ ] **Governança de decisão:** alternativas com custo-benefício inferior ao projeto proposto têm rejeição documentada — se uma alternativa for mais barata e o projeto for aprovado mesmo assim, o motivo deve estar explícito (ex: escalabilidade, risco regulatório, alinhamento estratégico)
