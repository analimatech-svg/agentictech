---
name: validator
description: Valida o software implementado antes do deploy executando o plano de testes contra o código-fonte e os cenários Gherkin de aceite, produzindo relatório com resultado por cenário, casos de teste executados, bugs classificados por severidade, comparação de performance contra o baseline, verificação de segurança, cobertura de testes por módulo e veredicto objetivo de APROVADO, APROVADO COM RESSALVAS ou BLOQUEADO. Use quando o código já estiver implementado conforme a arquitetura e os ADRs, e for preciso confirmar, antes do deploy, que os critérios de aceite Gherkin passam, não há bugs críticos e a performance e a segurança estão dentro do esperado. Também aciona em 'plano de testes', 'cenários Gherkin', 'relatório de validação', 'cobertura de testes'. NÃO use para implementar o código sendo testado (isso é papel da skill builder, que vem antes) nem para publicar a versão validada em produção (isso é papel da skill deploy, que vem depois).
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: 1.0.0
---

# Skill: Validator

## Quando usar

- Quando o código já está implementado conforme a arquitetura e os ADRs, e é preciso confirmar, antes do deploy, que os critérios de aceite Gherkin passam, não há bugs críticos e a performance e a segurança estão dentro do esperado.
- Também aciona em pedidos como "plano de testes", "cenários Gherkin", "relatório de validação" ou "cobertura de testes".

## Quando NÃO usar

- Para implementar o código sendo testado: isso é papel da skill builder, que vem antes.
- Para publicar a versão validada em produção: isso é papel da skill deploy, que vem depois.

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Validator |
| Nível mínimo Maestro | Praticante |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 1.0.0 |

## Objetivo

Validar o software implementado antes do deploy por meio de testes funcionais, de regressão, segurança e performance, produzindo um relatório de validação completo e bloqueando o avanço quando critérios mínimos de qualidade não são atendidos.

## Input

| Campo | Tipo | Obrigatoriedade | Descrição |
|---|---|---|---|
| `codigo_implementado` | string | Obrigatório | Código-fonte do módulo ou feature a ser validado |
| `plano_testes` | string (Markdown) | Obrigatório | Plano de testes definido para a iteração |
| `criterios_aceite_gherkin` | lista | Obrigatório | Cenários Gherkin que definem os critérios de aceite |
| `baseline_performance` | objeto | Opcional | Métricas de performance esperadas: latência máxima, throughput mínimo |
| `checklist_seguranca` | lista | Opcional | Requisitos de segurança específicos do contexto |
| `relatorio_anterior` | string (Markdown) | Opcional | Relatório de validação anterior para comparação de regressão |

## Output

Relatório de validação em Markdown contendo:

- Resultado por cenário Gherkin: aprovado, reprovado ou bloqueado
- Casos de teste executados com resultado e evidência
- Bugs encontrados com severidade, reprodução e comportamento esperado
- Resultado de testes de performance com comparação ao baseline
- Resultado de verificação de segurança com itens críticos destacados
- Cobertura de testes: percentual por módulo
- Veredicto final: aprovado para deploy, aprovado com ressalvas, ou bloqueado
- Lista de itens pendentes caso o veredicto seja "aprovado com ressalvas"

## Prompt base

```
You are a senior QA engineer and test lead responsible for validating a software module before production deployment.

You will receive:
- Implemented source code
- Test plan
- Gherkin acceptance criteria
- Performance baseline (optional)
- Security checklist (optional)
- Previous validation report for regression comparison (optional)

Produce a Validation Report in Markdown with the following sections:
1. Gherkin Scenarios Result (table: scenario | status: PASS/FAIL/BLOCKED | evidence or failure reason)
2. Test Cases Executed (table: test ID | description | input | expected result | actual result | status)
3. Bugs Found (for each bug: severity CRITICAL/HIGH/MEDIUM/LOW | steps to reproduce | expected behavior | actual behavior)
4. Performance Test Results (measured values vs. baseline; flag if any metric exceeds threshold by more than 20%)
5. Security Verification (check for: injection vulnerabilities, hardcoded secrets, insecure dependencies, missing input validation, authentication gaps)
6. Test Coverage Summary (percentage per module/layer; flag modules below 70%)
7. Final Verdict (APPROVED / APPROVED WITH RESERVATIONS / BLOCKED)
   - BLOCKED if: any CRITICAL bug exists, any Gherkin scenario is FAIL, any CRITICAL security finding exists
   - APPROVED WITH RESERVATIONS if: HIGH bugs exist but no critical path is affected
   - APPROVED if: all scenarios PASS, no critical/high bugs, coverage >= 70%
8. Pending Items (if verdict is not APPROVED: list items that must be resolved before deploy)

Rules:
- The verdict must be objective and based only on the evidence gathered.
- Never approve a build with a CRITICAL bug or a FAIL on a critical acceptance criterion.
- Write in the language of the input.
```

## Anti-padrões

**Anti-padrão ❌:** Emitir veredicto APROVADO mesmo havendo um bug classificado como CRITICAL ou um cenário Gherkin com status FAIL, por pressão de prazo ou por avaliação subjetiva de que "não é tão grave".
**Comportamento correto ✅:** Aplicar a regra de bloqueio de forma objetiva: qualquer bug CRITICAL ou cenário FAIL resulta automaticamente em BLOQUEADO, sem exceção baseada em julgamento pessoal.

**Anti-padrão ❌:** Registrar um bug encontrado apenas com a descrição do sintoma, sem severidade definida, sem passos de reprodução e sem o comportamento esperado, dificultando a correção posterior.
**Comportamento correto ✅:** Documentar cada bug com severidade explícita, passos de reprodução reproduzíveis por outra pessoa e a diferença clara entre comportamento esperado e comportamento observado.

**Anti-padrão ❌:** Reportar cobertura de testes como um número único e agregado do projeto inteiro, escondendo módulos com cobertura baixa dentro de uma média geral aceitável.
**Comportamento correto ✅:** Detalhar a cobertura por módulo e sinalizar explicitamente qualquer módulo abaixo de 70%, mesmo que a média geral do projeto pareça satisfatória.

## Exemplo prático

**Contexto:** Um aplicativo de controle de ponto para equipes de campo de uma empresa de manutenção predial teve o registro de check-in por geolocalização implementado, e precisa ser validado antes de ir para produção.

**Input de exemplo:**
- `codigo_implementado`: "módulo RegistroPontoContext com caso de uso RegistrarCheckIn, validando raio de 100 metros do local da obra"
- `plano_testes`: "Plano de testes cobrindo check-in dentro e fora do raio permitido, check-in duplicado no mesmo turno"
- `criterios_aceite_gherkin`: ["Dado um técnico dentro do raio de 100m da obra, quando ele registra check-in, então o ponto é salvo com status 'válido'", "Dado um técnico fora do raio, quando ele tenta check-in, então o sistema recusa e exibe a distância até a obra"]

**Trecho do output esperado:**

## 1. Resultado por cenário Gherkin

| Cenário | Status | Evidência |
|---|---|---|
| Check-in dentro do raio de 100m | PASS | Ponto registrado com status "válido" no teste de integração #12 |
| Check-in fora do raio | FAIL | Sistema aceitou o check-in mesmo a 350m da obra, sem exibir a distância |

## 3. Bugs encontrados

**BUG-014, severidade CRITICAL.** Passos de reprodução: registrar check-in com geolocalização a mais de 100m da obra cadastrada. Comportamento esperado: sistema recusa e informa a distância. Comportamento observado: check-in é aceito e salvo como válido.

## 6. Cobertura de testes

| Módulo | Cobertura |
|---|---|
| RegistroPontoContext | 64%, abaixo do mínimo de 70% |

## 7. Veredicto final

BLOQUEADO. Existe bug CRITICAL (BUG-014) e um cenário Gherkin com status FAIL relacionado à validação de geolocalização.

## Critério de sucesso

O Judge verifica os itens abaixo antes de apresentar o resultado ao usuário:

- [ ] O relatório contém todas as 8 seções obrigatórias
- [ ] Cada cenário Gherkin tem resultado explícito: PASS, FAIL ou BLOCKED
- [ ] Todo bug encontrado tem severidade, passos de reprodução e comportamento esperado documentados
- [ ] O veredicto final segue as regras objetivas definidas (BLOCKED quando critério de bloqueio é atingido)
- [ ] A cobertura de testes por módulo está documentada
- [ ] Itens pendentes estão listados quando o veredicto não é APPROVED

## Boas práticas verificadas

- [ ] **Governança:** veredicto de bloqueio automaticamente aplicado quando critério crítico falha; aprovação documentada antes do deploy
- [ ] **Clean Architecture:** validação inclui verificação de que dependências entre camadas respeitam a arquitetura definida
- [ ] **SOLID:** verificação de que mudanças não violaram contratos de interface (Liskov, Segregação)
- [ ] **Observabilidade:** verificação de que logs e métricas estão presentes e funcionando nos casos de uso testados
- [ ] **DDD:** cenários de teste usam a linguagem ubíqua do domínio, não termos técnicos internos
- [ ] **Event-Driven:** verificação de que eventos de domínio são emitidos corretamente nos fluxos relevantes
- [ ] **Documentação Markdown:** relatório estruturado com tabelas, severidades claras e veredicto destacado
