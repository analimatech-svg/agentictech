---
name: doc-rollback-plan
description: Gera o plano de rollback com critérios de acionamento objetivos e mensuráveis, tempo máximo para decisão, responsável pela decisão separado do responsável pela execução, sequência numerada de passos de reversão testados previamente, validação pós-rollback e contato de escalonamento. Use na fase de Deploy quando houver `plano_deploy`, `arquitetura` e `versao_estavel_anterior` definidos, especialmente quando o deploy envolver migração de banco de dados que precise de estratégia explícita de reversibilidade. Também aciona em 'plano de rollback', 'reversão de deploy', 'critério de rollback', 'reverter versão'. NÃO use para o runbook de tarefas operacionais recorrentes em geral (isso é doc-runbook, escopo mais amplo) nem para analisar a causa de um incidente já ocorrido, que é doc-postmortem.
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: 1.1.0
---

# Skill: Plano de Rollback

## Quando usar

- Na fase de Deploy, quando houver plano de deploy, arquitetura e a versão estável anterior definidos, especialmente quando o deploy envolver migração de banco de dados que precise de reversibilidade explícita.
- Também aciona em pedidos como "plano de rollback", "reversão de deploy", "critério de rollback" ou "reverter versão".

## Quando NÃO usar

- Para o runbook de tarefas operacionais recorrentes em geral (use doc-runbook, escopo mais amplo).
- Para analisar a causa de um incidente já ocorrido (use doc-postmortem).

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Deploy |
| Categoria | docs |
| Nível mínimo Maestro | Regente |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 1.1.0 |

## Objetivo

Gerar o plano de rollback com critérios objetivos de acionamento, sequência de passos para reversão, responsáveis pela decisão e pela execução, e contato de escalonamento.

## Input

| Campo | Tipo | Obrigatório | Descrição |
|---|---|---|---|
| plano_deploy | string (Markdown) | Sim | Plano de deploy correspondente, com etapas e validações definidas |
| arquitetura | string (Markdown) | Sim | Arquitetura de infraestrutura: servidores, banco de dados, serviços externos |
| versao_estavel_anterior | string | Sim | Versão que estava em produção antes do deploy (artefato, tag ou branch) |
| historico_rollbacks | string (Markdown) | Não | Registro de rollbacks anteriores: problemas encontrados e lições aprendidas |

## Output

- **Formato:** Markdown
- **Arquivo sugerido:** `docs/rollback-plan.md`
- **Campos obrigatórios:** critérios de acionamento objetivos, tempo máximo para decisão, responsável pela decisão, responsável pela execução, sequência de passos de reversão, validação pós-rollback, contato de escalonamento

## Prompt base

```
You are a specialized AI assistant for software documentation.
Generate a rollback plan based on the provided deploy plan and infrastructure architecture.

Include the following sections:
1. Rollback triggers: objective and measurable criteria (error rate above X% for N minutes, health check failing for N seconds, critical data inconsistency detected)
2. Decision timeline: maximum time to decide between continue, wait, or rollback after a trigger is detected
3. Decision authority: who has the authority to approve rollback
4. Execution steps: numbered, with responsible party, estimated duration and validation after each step
5. Post-rollback validation: how to confirm the system is stable in the previous version
6. Escalation contact: who to call if rollback also fails, with role and contact information

Notes:
- Rollback steps must be tested before the deploy, not theoretical
- Triggers must be objective, not based on subjective perception
- Database rollback steps must be explicit about migration reversibility

Language: Brazilian Portuguese

ANTI-PATTERNS — apply blocking rules:
- BLOCKED if: any rollback trigger is subjective or perception-based instead of measurable
  ❌ "Acionar rollback se o sistema parecer instável ou houver muitas reclamações dos usuários."
  ✅ "Acionar rollback se: (a) taxa de erros 5xx > 2% por 5 minutos consecutivos no painel de monitoramento, OU (b) health check do serviço de pagamentos falhar por mais de 60 segundos, OU (c) inconsistência de dados detectada na tabela 'orders' (pedidos criados sem ID de transação)."
- BLOCKED if: a rollback step does not identify who executes it and what the validation is after that step
  ❌ "3. Fazer o deploy da versão anterior."
  ✅ "3. Deploy da versão anterior (v2.2.4) | Responsável: DevOps on-call (Lucas Ferreira, +55 11 9XXXX-XXXX) | Comando: `kubectl set image deployment/api api=registry/api:v2.2.4` | Duração estimada: 4 minutos | Validação: health check retorna HTTP 200 em todos os pods (`kubectl get pods -n production`) antes de avançar para o passo 4."
- BLOCKED if: database migration reversal is not addressed explicitly when the deploy includes schema changes
  ❌ "Em caso de problemas, reverter para a versão anterior do banco de dados."
  ✅ "Migração M-047 (adição da coluna 'discount_code' na tabela 'orders'): REVERSÍVEL. Script de down-migration: `migrations/M-047-down.sql`. Executar ANTES do rollback da aplicação. Tempo estimado: 2 minutos. Impacto: dados de discount_code inseridos após o deploy serão perdidos — comunicar equipe de suporte antes de executar."
```

## Anti-padrões

**Anti-padrão ❌:** Definir o critério de acionamento como "se o sistema parecer instável ou houver muitas reclamações dos usuários", uma percepção subjetiva que atrasa a decisão durante o incidente.
**Comportamento correto ✅:** Definir critérios objetivos e mensuráveis, como "taxa de erros 5xx maior que 2% por 5 minutos consecutivos" ou "health check do serviço de pagamentos falhando por mais de 60 segundos".

**Anti-padrão ❌:** Descrever um passo de execução como "fazer o deploy da versão anterior", sem indicar quem executa, qual comando exato rodar e como validar o resultado.
**Comportamento correto ✅:** Detalhar cada passo com responsável nomeado, comando exato, duração estimada e validação, como no exemplo do comando `kubectl set image` com verificação de health check antes de avançar.

**Anti-padrão ❌:** Tratar a reversão de migração de banco de dados de forma genérica, como "em caso de problemas, reverter para a versão anterior do banco", sem indicar se a migração é reversível.
**Comportamento correto ✅:** Especificar explicitamente a reversibilidade de cada migração, com o script de down-migration, a ordem de execução em relação ao rollback da aplicação e o impacto de dados perdidos.

## Exemplo prático

**Contexto:** um marketplace de produtos artesanais vai fazer deploy de uma nova versão que adiciona uma coluna de cupom de desconto na tabela de pedidos, e precisa do plano de rollback antes de subir para produção.

**Input de exemplo:**
- `plano_deploy`: "Deploy da versão 3.5.0 inclui a migração M-112, que adiciona a coluna 'cupom_aplicado' na tabela 'pedidos'"
- `arquitetura`: "API em Kubernetes, banco PostgreSQL gerenciado, fila de eventos via SQS"
- `versao_estavel_anterior`: "v3.4.2"
- `historico_rollbacks`: "O último rollback, da v3.3.1, levou 12 minutos por falta de script de down-migration pronto"

**Trecho do output esperado:**
```
## Critérios de acionamento
Acionar rollback se: (a) taxa de erros 5xx maior que 2% por 5 minutos consecutivos, OU (b) health check do serviço de pedidos falhando por mais de 60 segundos.

## Passos de execução
3. Reverter a migração M-112, coluna 'cupom_aplicado'. Responsável: DBA on-call. Comando: psql -f migrations/M-112-down.sql. Duração estimada: 3 minutos. Validação: a consulta à tabela 'pedidos' não retorna mais a coluna 'cupom_aplicado'. Impacto: cupons aplicados após o deploy serão perdidos, comunicar a equipe de atendimento antes de executar.
4. Deploy da versão anterior, v3.4.2. Responsável: DevOps on-call. Duração estimada: 4 minutos. Validação: health check retorna HTTP 200 em todos os pods.

## Escalonamento
Se o rollback falhar, acionar Fernanda Rocha, Tech Lead de Plataforma, via WhatsApp, disponível das 8h às 22h.
```

## Critério de sucesso

- [ ] O critério de acionamento do rollback é objetivo e mensurável, sem termos como "se parecer instável" ou "se houver muitas reclamações"
- [ ] Os passos de rollback foram testados antes do deploy (não são teóricos) e isso está registrado no documento
- [ ] Há contato de escalonamento definido para o caso de o rollback também falhar, com nome, papel e forma de contato

## Boas práticas verificadas

- [ ] O tempo máximo para a decisão de rollback está definido para evitar paralisia durante incidente
- [ ] O plano diferencia o responsável pela decisão do responsável pela execução do rollback
- [ ] Reversão de migração de banco de dados é tratada explicitamente, com indicação de reversibilidade ou de estratégia alternativa quando não for reversível
- [ ] A validação pós-rollback inclui verificação dos principais fluxos de usuário, não apenas o health check do servidor
