---
name: doc-test-plan
description: Gera o plano de testes de uma funcionalidade ou release, definindo escopo (o que está coberto e o que está explicitamente fora), tipos de teste com cobertura mínima, ambientes disponíveis, critérios de entrada e saída, e responsáveis por tipo de teste. Use quando existirem requisitos funcionais e não funcionais, User Stories com critérios de aceitação em Gherkin e a descrição da arquitetura técnica (serviços, banco de dados, integrações), e for preciso decidir o que e como testar antes de gerar os casos concretos. Também aciona em 'plano de testes', 'test plan', 'escopo de teste', 'critério de entrada e saída'. NÃO use para detalhar os casos de teste individuais (isso é doc-test-cases, que consome este plano) nem para consolidar o resultado da execução dos testes (isso é doc-test-report).
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: "1.1.0"
---

# Skill: Plano de Testes

## Quando usar

- Quando existirem requisitos funcionais e não funcionais, User Stories com critérios de aceitação em Gherkin e a descrição da arquitetura técnica (serviços, banco de dados, integrações), e for preciso decidir o que e como testar antes de gerar os casos concretos.
- Quando o pedido mencionar plano de testes, test plan, escopo de teste ou critério de entrada e saída.

## Quando NÃO usar

- Para detalhar os casos de teste individuais (use doc-test-cases, que consome este plano).
- Para consolidar o resultado da execução dos testes (use doc-test-report).

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Validator |
| Categoria | docs |
| Nível mínimo Maestro | Praticante |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 1.1.0 |

## Objetivo

Gerar o plano de testes de uma funcionalidade ou release, definindo escopo, tipos de teste, ambientes, critérios de entrada e saída e responsáveis.

## Input

| Campo | Tipo | Obrigatório | Descrição |
|---|---|---|---|
| requisitos | string (Markdown) | Sim | Requisitos funcionais e não funcionais da funcionalidade ou release |
| user_stories | string (Markdown) | Sim | User Stories com critérios de aceitação no formato Gherkin (Given/When/Then) |
| arquitetura | string (Markdown) | Sim | Descrição da arquitetura técnica: serviços, banco de dados, integrações externas |
| ambientes_disponiveis | lista de strings | Não | Ambientes disponíveis para teste (dev, staging, homologação, produção) |
| equipe | lista de strings | Não | Nomes e papéis dos membros da equipe de testes |

## Output

- **Formato:** Markdown
- **Arquivo sugerido:** `docs/test-plan.md`
- **Campos obrigatórios:** escopo do teste, tipos de teste com cobertura mínima, critério de entrada, critério de saída, ambientes, responsáveis por tipo de teste

## Prompt base

```
You are a specialized AI assistant for software documentation.
Generate a test plan based on the provided requirements and user stories.

Include the following sections:
1. Scope: what is covered and what is explicitly out of scope
2. Test types: functional, regression, performance, security (each with minimum coverage defined)
3. Entry criteria: measurable conditions that must be met before testing begins
4. Exit criteria: measurable conditions that define when testing is complete
5. Required environments: configuration and data needed per environment
6. Responsible parties: who executes and who approves each test type

Language: Brazilian Portuguese

ANTI-PATTERNS — apply blocking rules:
- BLOCKED if: entry or exit criteria are not measurable (contain words like "suficiente", "adequado", "estável")
  ❌ "Critério de saída: testes concluídos e sistema estável."
  ✅ "Critério de saída: 95% dos casos de teste passando, zero bugs de severidade crítica em aberto, tempo de resposta p95 abaixo de 400ms no ambiente de homologação com carga de 100 usuários simultâneos."
- BLOCKED if: a test type has no defined minimum coverage
  ❌ "Testes de regressão serão executados conforme disponibilidade da equipe."
  ✅ "Testes de regressão: 100% dos casos do suite core (45 casos) + 80% dos casos das funcionalidades adjacentes modificadas (estimado: 12 casos)."
- BLOCKED if: any test type has no named responsible party
  ❌ "Testes de performance serão feitos pelo time."
  ✅ "Testes de performance: execução — Carla Mendes (QA Sênior); aprovação — Roberto Lima (Tech Lead)."
```

## Anti-padrões

**Anti-padrão ❌:** Definir o critério de saída com termos subjetivos como "sistema estável" ou "testes concluídos", sem número que permita verificar objetivamente se o critério foi atingido.
**Comportamento correto ✅:** Expressar o critério de saída em números concretos, como percentual mínimo de casos aprovados, zero bugs críticos em aberto e limite de tempo de resposta sob carga definida.

**Anti-padrão ❌:** Listar tipos de teste (regressão, performance, segurança) sem definir cobertura mínima, deixando a decisão de quanto testar a critério de quem executa no momento.
**Comportamento correto ✅:** Definir para cada tipo de teste a cobertura mínima em número absoluto de casos ou percentual do suite, para que o escopo real do esforço de teste seja claro antes da execução.

**Anti-padrão ❌:** Não nomear responsável por um tipo de teste, atribuindo a execução genericamente "ao time", o que dilui a responsabilidade quando o teste não é executado.
**Comportamento correto ✅:** Nomear explicitamente quem executa e quem aprova cada tipo de teste, incluindo testes de performance e segurança que costumam ficar sem dono.

## Exemplo prático

**Contexto:** Uma rede de farmácias está implementando a emissão de notas fiscais eletrônicas integrada à SEFAZ e precisa do plano de testes antes de detalhar os casos concretos.

**Input de exemplo:**
- `requisitos`: RF-01: o sistema deve emitir a NF-e em até 5 segundos após a confirmação da venda no caixa...
- `user_stories`: US-022: Como operador de caixa, quero que a NF-e seja emitida automaticamente ao fechar a venda, para não precisar digitar os dados manualmente
- `arquitetura`: serviço de emissão em Java integrado à SEFAZ via webservice SOAP, fila RabbitMQ para reprocessamento de falhas de comunicação
- `ambientes_disponiveis`: homologação SEFAZ, produção

**Trecho do output esperado:**

1. Escopo: cobre a emissão de NF-e no fechamento de venda e o reprocessamento automático em caso de indisponibilidade da SEFAZ. Fora de escopo: emissão de NF-e para devoluções, tratada em release futura.

3. Critério de entrada: 100% dos casos de teste escritos e revisados, ambiente de homologação SEFAZ disponível e certificado digital de teste válido instalado.

4. Critério de saída: 95% dos casos de teste passando, zero notas rejeitadas pela SEFAZ por erro de schema, tempo médio de emissão abaixo de 5 segundos em 50 vendas simuladas consecutivas.

6. Responsáveis: testes funcionais, execução Patrícia Souza (QA), aprovação Renato Alves (Tech Lead); testes de integração com SEFAZ, execução e aprovação Patrícia Souza.

## Critério de sucesso

- [ ] O critério de entrada é mensurável e objetivo (ex: 100% dos casos de teste escritos, ambiente de homologação disponível e com dados atualizados)
- [ ] O critério de saída é mensurável e objetivo (ex: 95% dos casos passando, zero bugs críticos em aberto)
- [ ] Cada tipo de teste tem cobertura mínima expressa em porcentagem ou número absoluto de casos
- [ ] O escopo deixa explícito o que está fora dos testes desta release
- [ ] Cada tipo de teste tem pelo menos um responsável nomeado

## Boas práticas verificadas

- [ ] Testes de regressão cobrem as funcionalidades adjacentes que podem ter sido afetadas pelas mudanças
- [ ] Testes de performance têm baseline definido (tempo de resposta aceitável, volume de requisições)
- [ ] Testes de segurança mencionam pelo menos OWASP Top 10 para aplicações web
- [ ] O plano prevê o que acontece se o critério de entrada não for atingido na data prevista
