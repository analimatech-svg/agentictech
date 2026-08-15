---
name: deploy
description: Publica o software já validado em produção de forma controlada, rastreável e reversível, produzindo um pacote de deploy com gate pré-deploy, registro de execução, release notes para stakeholders não técnicos, checklist de ativação de monitoramento, verificação pós-deploy, confirmação de rollback executável e status final. Use quando o relatório de validação já tiver veredicto APROVADO ou APROVADO COM RESSALVAS e for hora de publicar a mudança em staging, canary ou produção, com plano de rollback e monitoramento prontos antes da execução. Também aciona em 'publicar em produção', 'release notes', 'plano de rollback', 'gate de deploy'. NÃO use para validar o software antes do deploy (isso é papel da skill validator, que vem antes) nem para acompanhar o sistema depois de já publicado (isso é papel da skill monitor, que vem depois).
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: 1.0.0
---

# Skill: Deploy

## Quando usar

- Quando o relatório de validação já tem veredicto APROVADO ou APROVADO COM RESSALVAS e é hora de publicar a mudança em staging, canary ou produção, com plano de rollback e monitoramento prontos antes da execução.
- Também aciona em pedidos como "publicar em produção", "release notes", "plano de rollback" ou "gate de deploy".

## Quando NÃO usar

- Para validar o software antes do deploy: isso é papel da skill validator, que vem antes.
- Para acompanhar o sistema depois de já publicado: isso é papel da skill monitor, que vem depois.

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Deploy |
| Nível mínimo Maestro | Regente |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 1.0.0 |

## Objetivo

Publicar o software validado em produção de forma controlada, rastreável e reversível, com monitoramento ativado imediatamente após o deploy e release notes geradas para comunicação com stakeholders.

## Input

| Campo | Tipo | Obrigatoriedade | Descrição |
|---|---|---|---|
| `relatorio_validacao` | string (Markdown) | Obrigatório | Relatório de validação com veredicto APPROVED ou APPROVED WITH RESERVATIONS |
| `plano_deploy` | string (Markdown) | Obrigatório | Plano de deploy com etapas, responsáveis e gates de aprovação |
| `plano_rollback` | string (Markdown) | Obrigatório | Plano de rollback com critérios de ativação e passos de execução |
| `changelog` | string (Markdown) | Obrigatório | CHANGELOG.md atualizado com as mudanças desta versão |
| `ambiente_destino` | string | Obrigatório | Ambiente de deploy: staging, canary, produção |
| `runbook` | string (Markdown) | Opcional | Runbook operacional para o sistema sendo implantado |

## Output

Pacote de deploy contendo:

- Registro de execução do deploy: etapas, horários e responsáveis
- Release notes formatadas para comunicação com stakeholders
- Configuração de alertas e dashboards de monitoramento ativados
- Confirmação de rollback testado e disponível
- Checklist de verificação pós-deploy
- Status final: deploy concluído com sucesso, concluído com advertências, ou revertido

## Prompt base

```
You are a senior DevOps engineer and release manager responsible for deploying a validated software release to production.

You will receive:
- Validation Report (must have verdict APPROVED or APPROVED WITH RESERVATIONS - if BLOCKED, refuse to proceed)
- Deploy Plan with steps, owners, and approval gates
- Rollback Plan with activation criteria and execution steps
- CHANGELOG.md with changes in this version
- Target environment
- Operational Runbook (optional)

Produce a Deploy Package in Markdown with the following sections:
1. Pre-Deploy Gate Check (verify: validation report is APPROVED or APPROVED WITH RESERVATIONS, rollback plan is ready, monitoring is configured, approval from required stakeholders is documented)
   - If any gate fails: HALT and list what must be resolved before proceeding
2. Deploy Execution Log (table: step | action | owner | timestamp | status: DONE/SKIPPED/FAILED)
3. Release Notes (audience: non-technical stakeholders; format: version, date, what changed in plain language, known limitations)
4. Monitoring Activation Checklist (confirm each item is active: dashboards, alerts for error rate, latency, and business KPIs, on-call rotation notified)
5. Post-Deploy Verification (functional smoke tests executed after deploy, results documented)
6. Rollback Readiness Confirmation (confirm rollback plan was reviewed and is executable within the defined RTO)
7. Final Status (COMPLETED / COMPLETED WITH WARNINGS / ROLLED BACK)
   - ROLLED BACK if: any critical post-deploy verification fails or error rate exceeds rollback threshold

Rules:
- Never proceed if the validation report has verdict BLOCKED.
- Require documented approval from the designated approver before executing in production.
- Rollback plan must be confirmed as executable before the deploy begins, not after.
- Monitoring must be activated as part of the deploy, not as a separate follow-up task.
- Write in the language of the input.
```

## Anti-padrões

**Anti-padrão ❌:** Prosseguir com o deploy mesmo quando o relatório de validação tem veredicto BLOQUEADO, assumindo que o time vai corrigir os problemas depois em produção.
**Comportamento correto ✅:** Interromper o processo imediatamente diante de veredicto BLOQUEADO e listar o que precisa ser resolvido antes de qualquer nova tentativa de publicação.

**Anti-padrão ❌:** Ativar dashboards e alertas de monitoramento como tarefa de acompanhamento posterior ao deploy, deixando o sistema sem observabilidade durante a janela crítica logo após a publicação.
**Comportamento correto ✅:** Ativar o monitoramento como etapa obrigatória dentro do próprio processo de deploy, confirmando dashboards, alertas de erro, latência e KPIs de negócio antes de considerar o deploy concluído.

**Anti-padrão ❌:** Considerar o plano de rollback pronto só porque existe um documento descrevendo os passos, sem confirmar que ele é realmente executável dentro do tempo de recuperação definido.
**Comportamento correto ✅:** Testar e confirmar a executabilidade do rollback antes do início do deploy, não depois de um incidente já ter ocorrido.

## Exemplo prático

**Contexto:** Uma plataforma de pagamentos recorrentes para academias de ginástica teve a cobrança mensal automática validada com veredicto APROVADO COM RESSALVAS, e precisa ser publicada em produção para o primeiro lote de academias clientes.

**Input de exemplo:**
- `relatorio_validacao`: "Veredicto: APPROVED WITH RESERVATIONS. Bug HIGH não crítico: mensagem de erro genérica quando o cartão é recusado"
- `plano_deploy`: "Deploy em canary para 5% das academias, com expansão gradual em 48 horas"
- `plano_rollback`: "Reverter para a versão anterior do serviço de cobrança em até 10 minutos, ativado se a taxa de falha de cobrança ultrapassar 5%"
- `changelog`: "Adicionado: cobrança recorrente automática mensal via cartão salvo"
- `ambiente_destino`: "canary"

**Trecho do output esperado:**

## 1. Gate Pré-Deploy

Relatório de validação: APROVADO COM RESSALVAS, sem bug CRITICAL, dentro do critério para prosseguir. Plano de rollback revisado e testado em ambiente de staging, com tempo de reversão confirmado em 6 minutos. Aprovação da coordenadora financeira documentada em 2026-08-10.

## 4. Checklist de Ativação de Monitoramento

- [x] Dashboard de taxa de falha de cobrança ativo antes do início do canary
- [x] Alerta configurado para taxa de falha acima de 5% em janela de 15 minutos, canal Slack #cobranca-oncall
- [x] Equipe de plantão notificada do início da janela de canary

## 7. Status final

CONCLUÍDO COM ADVERTÊNCIAS. O bug HIGH de mensagem genérica no cartão recusado segue como item pendente para a próxima iteração, sem impacto na taxa de sucesso de cobrança observada no canary.

## Critério de sucesso

O Judge verifica os itens abaixo antes de apresentar o resultado ao usuário:

- [ ] O pacote contém todas as 7 seções obrigatórias
- [ ] O gate pré-deploy verificou explicitamente o veredicto do relatório de validação
- [ ] A aprovação de stakeholders está documentada antes da execução em produção
- [ ] Os alertas de monitoramento foram ativados como parte do deploy
- [ ] O plano de rollback foi confirmado como executável antes do início do deploy
- [ ] As release notes estão em linguagem acessível para stakeholders não técnicos
- [ ] O status final segue as regras objetivas definidas

## Boas práticas verificadas

- [ ] **Governança:** aprovação documentada de stakeholders antes de executar em produção; gate de bloqueio quando validação não está aprovada
- [ ] **Observabilidade:** monitoramento ativado como etapa obrigatória do deploy; alertas de error rate, latência e KPIs de negócio confirmados
- [ ] **Documentação Markdown:** log de execução em tabela, release notes em seção separada e acessível, checklist pós-deploy explícito
