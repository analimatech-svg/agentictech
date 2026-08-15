---
name: doc-test-report
description: Gera o relatório consolidado de execução dos testes, com total de casos, taxa de aprovação, cobertura em número e porcentagem, bugs bloqueantes separados dos não bloqueantes por severidade, e uma recomendação explícita de go ou no-go para o deploy com justificativa. Use quando os casos de teste já tiverem sido executados (com status Passou, Falhou ou Bloqueado), os bugs já estiverem registrados com severidade, e existir um plano de testes com critérios de saída definidos para comparar o resultado. Também aciona em 'relatório de testes', 'test report', 'go ou no-go', 'resultado da execução dos testes'. NÃO use para definir os casos que serão executados (isso é doc-test-cases) nem para definir o escopo e critérios de saída antes da execução (isso é doc-test-plan).
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: "1.1.0"
---

# Skill: Relatório de Testes

## Quando usar

- Quando os casos de teste já tiverem sido executados (com status Passou, Falhou ou Bloqueado), os bugs já estiverem registrados com severidade, e existir um plano de testes com critérios de saída para comparar o resultado.
- Quando o pedido mencionar relatório de testes, test report, go ou no-go, ou resultado da execução dos testes.

## Quando NÃO usar

- Para definir os casos que serão executados (use doc-test-cases).
- Para definir o escopo e os critérios de saída antes da execução (use doc-test-plan).

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Validator |
| Categoria | docs |
| Nível mínimo Maestro | Praticante |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 1.1.0 |

## Objetivo

Gerar o relatório consolidado de execução dos testes, com métricas de cobertura, bugs encontrados e recomendação explícita de go ou no-go para o deploy.

## Input

| Campo | Tipo | Obrigatório | Descrição |
|---|---|---|---|
| casos_executados | lista de objetos | Sim | Lista de casos de teste com status de execução (Passou, Falhou, Bloqueado) |
| bugs_registrados | lista de objetos | Sim | Lista de bugs encontrados com severidade (crítica, alta, média, baixa) |
| plano_testes | string (Markdown) | Sim | Plano de testes com critérios de saída definidos |
| data_execucao | string | Sim | Período de execução dos testes (data de início e data de fim) |
| ambiente | string | Não | Ambiente em que os testes foram executados (staging, homologação, etc.) |

## Output

- **Formato:** Markdown
- **Arquivo sugerido:** `docs/test-report.md`
- **Campos obrigatórios:** total de casos, passaram, falharam, bloqueados, cobertura em número e porcentagem, bugs bloqueantes separados dos não bloqueantes, recomendação go ou no-go com justificativa

## Prompt base

```
You are a specialized AI assistant for software documentation.
Generate a test execution report based on the provided test cases and bugs.

Include the following sections:
1. Executive summary: total cases, pass rate, coverage percentage
2. Results by type: functional, regression, performance, security
3. Blocking bugs: list with ID, title, severity and impacted user flow
4. Non-blocking bugs: list with ID, title, severity and risk assessment
5. Comparison with exit criteria from the test plan
6. Go / No-go recommendation with explicit justification

Language: Brazilian Portuguese

ANTI-PATTERNS — apply blocking rules:
- BLOCKED if: the go/no-go recommendation is missing, implicit, or not tied to exit criteria
  ❌ "Os testes foram executados. A maioria dos casos passou. Existem alguns problemas em aberto."
  ✅ "NO-GO — 87/100 casos passaram (87%). Critério de saída exige 95%. 2 bugs críticos bloqueiam o fluxo de checkout: BUG-014 e BUG-017. Recomendação: corrigir os bloqueantes e re-executar o suite de regressão antes de prosseguir com o deploy."
- BLOCKED if: any bug in the blocking list has no severity classification or no impacted user flow
  ❌ "BUG-014: erro na tela de pagamento."
  ✅ "BUG-014 | Severidade: Crítica | Pagamento com cartão de crédito falha quando o CVV tem 4 dígitos (cartões Amex) | Fluxo afetado: checkout — etapa 3/4 | Bloqueante para deploy: SIM | Workaround disponível: NÃO."
- BLOCKED if: coverage is expressed only as a percentage without the absolute numbers
  ❌ "Cobertura de testes: 92%."
  ✅ "Cobertura de testes: 92% (92/100 casos planejados executados). Casos não executados: 8 — bloqueados por indisponibilidade do ambiente de integração nos dias 03 e 04/07."
```

## Anti-padrões

**Anti-padrão ❌:** Encerrar o relatório sem uma recomendação explícita de go ou no-go, deixando frases vagas como "a maioria dos casos passou" para que o leitor decida por conta própria se o deploy pode seguir.
**Comportamento correto ✅:** Declarar explicitamente go ou no-go, com justificativa que compara o resultado obtido contra os critérios de saída definidos no plano de testes.

**Anti-padrão ❌:** Listar um bug bloqueante sem severidade classificada e sem indicar qual fluxo de usuário ele afeta, dificultando priorizar a correção.
**Comportamento correto ✅:** Registrar cada bug bloqueante com severidade, fluxo de usuário impactado, se existe workaround e se ele de fato impede o deploy.

**Anti-padrão ❌:** Reportar a cobertura apenas em percentual ("92% de cobertura"), sem informar os números absolutos nem o motivo dos casos não executados.
**Comportamento correto ✅:** Expressar a cobertura em número absoluto e percentual do total planejado, explicando o motivo de qualquer caso não executado.

## Exemplo prático

**Contexto:** Um marketplace de artesanato executou o suite de testes do novo checkout antes do lançamento e precisa da recomendação de go ou no-go para o deploy em produção.

**Input de exemplo:**
- `casos_executados`: [{id: "TC-101", status: "Passou"}, {id: "TC-114", status: "Falhou"}, ...]
- `bugs_registrados`: [{id: "BUG-009", severidade: "Crítica", descricao: "cupom de desconto duplica o valor abatido quando o pagamento é via PIX"}]
- `plano_testes`: critério de saída exige 95% dos casos passando e zero bugs críticos abertos
- `data_execucao`: de 2026-08-04 a 2026-08-08
- `ambiente`: homologação

**Trecho do output esperado:**

1. Sumário executivo: 112 de 120 casos executados passaram (93%). Critério de saída exige 95%. 1 bug crítico bloqueia o checkout via PIX.

3. Bugs bloqueantes:

| ID | Severidade | Descrição | Fluxo afetado | Bloqueante | Workaround |
|---|---|---|---|---|---|
| BUG-009 | Crítica | Cupom de desconto duplica o valor abatido no pagamento via PIX, gerando cobrança menor que o correto | Checkout, etapa de pagamento | Sim | Não |

6. Recomendação: NO-GO. 112/120 casos passaram (93%), abaixo do critério de saída de 95%. O bug BUG-009 causa perda financeira direta no checkout via PIX. Recomendação: corrigir BUG-009, reexecutar o suite de pagamento e reavaliar antes de liberar o deploy.

## Critério de sucesso

- [ ] A recomendação de go ou no-go é explícita, está destacada no documento e tem justificativa baseada nos critérios de saída do plano de testes
- [ ] Os bugs bloqueantes estão listados separadamente dos não bloqueantes, com indicação do fluxo de usuário afetado
- [ ] A cobertura está expressa em número absoluto de casos e em porcentagem do total planejado
- [ ] O relatório compara os resultados obtidos com os critérios de saída definidos no plano de testes

## Boas práticas verificadas

- [ ] O sumário executivo é legível por gestores sem conhecimento técnico detalhado
- [ ] Cada bug bloqueante tem indicação de qual critério de saída ele impede de atingir
- [ ] Bugs não bloqueantes têm avaliação de risco para produção (probabilidade de impacto ao usuário)
- [ ] O relatório registra o ambiente exato em que os testes foram executados (versão do sistema, data dos dados)
