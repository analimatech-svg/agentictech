---
name: doc-test-cases
description: Gera os casos de teste derivados dos critérios de aceitação Gherkin das User Stories, cobrindo o fluxo feliz de cada cenário, fluxos de erro (entradas inválidas, sistema indisponível, acesso não autorizado) e edge cases (valores vazios, limites máximos, caracteres especiais), sempre com ID do caso, pré-condição, passos numerados, resultado esperado e status de execução. Use quando já existirem User Stories com critérios de aceitação em Gherkin (Dado/Quando/Então) e um plano de testes com escopo definido, e for necessário detalhar os casos concretos que serão executados. Também aciona em 'casos de teste', 'test cases', 'cenários de teste', 'derivar Gherkin'. NÃO use para definir o escopo e os tipos de teste de uma release (isso é doc-test-plan, que vem antes) nem para consolidar o resultado da execução desses casos (isso é doc-test-report, que vem depois).
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: "1.1.0"
---

# Skill: Casos de Teste

## Quando usar

- Quando já existirem User Stories com critérios de aceitação em Gherkin (Dado/Quando/Então) e um plano de testes com escopo definido, e for preciso detalhar os casos concretos que serão executados.
- Quando o pedido mencionar casos de teste, test cases, cenários de teste ou derivar Gherkin.

## Quando NÃO usar

- Para definir o escopo e os tipos de teste de uma release (use doc-test-plan, que vem antes).
- Para consolidar o resultado da execução desses casos (use doc-test-report, que vem depois).

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Validator |
| Categoria | docs |
| Nível mínimo Maestro | Praticante |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 1.1.0 |

## Objetivo

Gerar os casos de teste derivados dos critérios de aceitação Gherkin das User Stories, cobrindo fluxos felizes, cenários de erro e edge cases.

## Input

| Campo | Tipo | Obrigatório | Descrição |
|---|---|---|---|
| user_stories | string (Markdown) | Sim | User Stories com critérios de aceitação no formato Gherkin (Given/When/Then) |
| plano_testes | string (Markdown) | Sim | Plano de testes com escopo e tipos de teste definidos |
| sistema_descricao | string | Não | Descrição do comportamento atual do sistema, para identificar regressões possíveis |

## Output

- **Formato:** Markdown
- **Arquivo sugerido:** `docs/test-cases.md`
- **Campos obrigatórios:** ID do caso, descrição, pré-condição, passos de execução numerados, resultado esperado, resultado real (coluna para preenchimento durante execução), status (Passou / Falhou / Bloqueado)

## Prompt base

```
You are a specialized AI assistant for software documentation.
Generate test cases derived from the provided Gherkin acceptance criteria.

For each Gherkin scenario, produce at least one test case.
Also generate additional cases for:
- Error flows (invalid inputs, system unavailable, unauthorized access)
- Edge cases (empty values, maximum limits, special characters)
- Regression scenarios for adjacent features

Each test case must include:
- ID: TC-NNN (sequential)
- Description: one sentence explaining what is being tested
- Pre-condition: system state required before execution
- Steps: numbered, deterministic actions (no ambiguity)
- Expected result: observable and verifiable outcome
- Actual result: empty field for execution time
- Status: empty field (Passou / Falhou / Bloqueado)

Language: Brazilian Portuguese
```

## Anti-padrões

**Anti-padrão ❌:** Gerar apenas casos de teste para o caminho feliz de cada cenário Gherkin, ignorando fluxos de erro e edge cases, deixando comportamentos de falha sem cobertura.
**Comportamento correto ✅:** Para cada cenário Gherkin, gerar também casos de entrada inválida, indisponibilidade de sistema, acesso não autorizado e valores extremos (vazio, limite máximo, caracteres especiais).

**Anti-padrão ❌:** Escrever passos de execução ambíguos como "testar o login" ou "verificar se funciona", que dependem da interpretação de quem executa o teste.
**Comportamento correto ✅:** Escrever passos numerados e determinísticos, com ações específicas que qualquer testador consegue reproduzir e obter o mesmo resultado.

**Anti-padrão ❌:** Descrever o resultado esperado de forma subjetiva, como "a tela deve parecer correta", que não pode ser verificado de forma objetiva nem automatizado depois.
**Comportamento correto ✅:** Descrever o resultado esperado como um fato observável e verificável, por exemplo o texto exibido na tela, o código de retorno da API ou o valor gravado no banco de dados.

## Exemplo prático

**Contexto:** Um sistema de reserva de salas de coworking já tem a User Story do fluxo de reserva por hora com critérios de aceite em Gherkin e precisa dos casos de teste concretos antes da execução.

**Input de exemplo:**
- `user_stories`: US-014: Como Marcos, associado do coworking, quero reservar uma sala por hora, para garantir o espaço antes de sair de casa. Cenário: Dado que a sala Aurora está disponível às 14h, Quando Marcos reserva o horário das 14h às 15h, Então a reserva é confirmada e a sala aparece como ocupada para outros associados
- `plano_testes`: Escopo cobre fluxo de reserva, cancelamento e conflito de horário. Tipos de teste: funcional e regressão
- `sistema_descricao`: reserva mínima de 30 minutos e máxima de 4 horas consecutivas por associado

**Trecho do output esperado:**

| ID | Descrição | Pré-condição | Passos | Resultado esperado | Status |
|---|---|---|---|---|---|
| TC-014 | Reservar sala disponível por 1 hora | Sala Aurora livre às 14h | 1. Acessar tela de reservas. 2. Selecionar sala Aurora. 3. Escolher horário 14h às 15h. 4. Confirmar reserva | Reserva aparece como confirmada e a sala Aurora fica indisponível para outros associados entre 14h e 15h | |
| TC-015 | Tentar reservar sala já ocupada no mesmo horário | Sala Aurora reservada por outro associado das 14h às 15h | 1. Acessar tela de reservas. 2. Selecionar sala Aurora. 3. Escolher horário 14h às 15h. 4. Confirmar reserva | Sistema exibe a mensagem "Horário indisponível para esta sala" e não cria a reserva | |
| TC-016 | Tentar reservar por 5 horas consecutivas | Sala Aurora livre no período solicitado | 1. Acessar tela de reservas. 2. Selecionar sala Aurora. 3. Escolher horário das 9h às 14h. 4. Confirmar reserva | Sistema bloqueia a confirmação e exibe "Reserva máxima de 4 horas consecutivas" | |

## Critério de sucesso

- [ ] Cada critério Gherkin tem pelo menos um caso de teste correspondente identificado pelo ID da User Story
- [ ] Os casos incluem cenários de erro (entrada inválida, falha de sistema, acesso não autorizado)
- [ ] Os casos incluem edge cases (campos vazios, valores no limite máximo e mínimo, caracteres especiais)
- [ ] Os passos de execução são determinísticos: qualquer testador consegue reproduzir o mesmo resultado seguindo os passos
- [ ] O formato permite automatização futura (passos são ações específicas, sem ambiguidade)

## Boas práticas verificadas

- [ ] IDs são sequenciais e únicos em todo o documento
- [ ] Pré-condições descrevem o estado do sistema e dos dados, não apenas "estar logado"
- [ ] Resultado esperado é observável (o que aparece na tela, o que é retornado pela API, o que é gravado no banco)
- [ ] Casos de teste de performance e segurança são separados dos funcionais por seção
