---
name: doc-deploy-plan
description: Gera o plano de deploy com sequência numerada de passos, responsável por cada passo, validação após cada etapa crítica, janela de manutenção com critério de cancelamento e critérios objetivos de sucesso, a partir da descrição do software já validado, da arquitetura de infraestrutura e, quando disponível, do histórico de deploys anteriores. Use quando o usuário estiver prestes a publicar uma versão em produção e precisar de um checklist pré-deploy, passo a passo de execução e plano de rollback claros para a equipe responsável. Também aciona em 'plano de deploy', 'checklist de publicação', 'janela de manutenção', 'rollback'. NÃO use para gerar o changelog textual da release (isso é doc-changelog) nem para documentar a arquitetura de infraestrutura em si (isso é doc-architecture).
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: 1.1.0
---

# Skill: Plano de Deploy

## Quando usar

- Quando o usuário estiver prestes a publicar uma versão em produção e precisar de um checklist pré-deploy, passo a passo de execução e plano de rollback claros para a equipe responsável.
- Também aciona em pedidos como "plano de deploy", "checklist de publicação", "janela de manutenção" ou "rollback".

## Quando NÃO usar

- Para gerar o changelog textual da release (isso é a skill doc-changelog).
- Para documentar a arquitetura de infraestrutura em si (isso é a skill doc-architecture).

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Deploy |
| Categoria | docs |
| Nível mínimo Maestro | Regente |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 1.1.0 |

## Objetivo

Gerar o plano de deploy com sequência de passos, validações intermediárias, janela de manutenção, responsáveis e critérios objetivos de sucesso.

## Input

| Campo | Tipo | Obrigatório | Descrição |
|---|---|---|---|
| software_validado | string | Sim | Descrição do software que será publicado (versão, artefatos gerados, resultado dos testes) |
| arquitetura | string (Markdown) | Sim | Arquitetura de infraestrutura: servidores, banco de dados, serviços externos, CDN, filas |
| historico_deploys | string (Markdown) | Não | Registro de deploys anteriores: problemas encontrados, tempo médio de execução, itens de atenção |
| janela_manutencao | objeto | Não | Janela de manutenção proposta (horário, duração máxima, critério de cancelamento) |
| equipe | lista de strings | Não | Nomes e papéis dos responsáveis pelo deploy |

## Output

- **Formato:** Markdown
- **Arquivo sugerido:** `docs/deploy-plan.md`
- **Campos obrigatórios:** sequência numerada de passos, responsável por cada passo, validação após cada etapa crítica, janela de manutenção com critério de cancelamento, critérios de sucesso do deploy

## Prompt base

```
You are a specialized AI assistant for software documentation.
Generate a deploy plan based on the provided architecture and software context.

Include the following sections:
1. Pre-deploy checklist: artifacts validated, approvals obtained, team notified
2. Execution steps: numbered, with responsible party and estimated duration per step
3. Intermediate validations: smoke tests or health checks after critical steps (database migrations, service restarts, CDN cache invalidation)
4. Maintenance window: start time, maximum duration, cancellation criteria
5. Success criteria: observable and measurable conditions that confirm the deploy succeeded
6. Contacts: who to call if a step fails, with role and contact information

Language: Brazilian Portuguese
```

## Anti-padrões

**Anti-padrão ❌:** Listar um passo crítico do deploy, como migração de banco de dados, sem indicar nenhum responsável nomeado ou papel encarregado de executá-lo.
**Comportamento correto ✅:** Atribuir a cada passo do plano um responsável nomeado ou um papel claro (ex: "Tech Lead", "DBA"), para que não haja ambiguidade sobre quem executa em caso de falha.

**Anti-padrão ❌:** Definir o critério de sucesso do deploy como "tudo funcionando normalmente", sem condição observável ou mensurável.
**Comportamento correto ✅:** Definir critérios de sucesso objetivos e verificáveis, como "health check retorna HTTP 200" ou "taxa de erro abaixo de 0,1% por 5 minutos".

**Anti-padrão ❌:** Sequenciar os passos do deploy sem respeitar dependências técnicas, por exemplo reiniciando o serviço da aplicação antes de aplicar a migração de banco que ele depende.
**Comportamento correto ✅:** Ordenar os passos respeitando as dependências técnicas reais (banco antes da aplicação, migração antes do serviço que consome os novos campos).

## Exemplo prático

**Contexto:** Um banco digital vai publicar a versão 4.2.0 do app mobile de pagamentos por PIX, que inclui uma migração de banco para suportar chaves PIX por telefone.

**Input de exemplo:**
- `software_validado`: versão 4.2.0 do serviço `pix-service`, testes de carga aprovados, artefato Docker gerado e assinado
- `arquitetura`: serviço em Kubernetes atrás de load balancer, banco PostgreSQL primário com réplica, fila Kafka para eventos de transação
- `historico_deploys`: o último deploy de migração levou 12 minutos e exigiu pausa temporária das transações
- `janela_manutencao`: 02h às 03h de domingo, duração máxima de 40 minutos, cancelamento automático se a migração não concluir em 15 minutos
- `equipe`: ["Rafael, Tech Lead", "Juliana, DBA"]

**Trecho do output esperado:**
```markdown
## 2. EXECUTION STEPS
1. Aplicar migração de banco para nova coluna `chave_telefone` (Responsável: Juliana, DBA | ~10 min)
2. Validar migração com query de contagem de registros migrados (Responsável: Juliana, DBA | ~2 min)
3. Publicar nova versão do `pix-service` no Kubernetes via rolling update (Responsável: Rafael, Tech Lead | ~8 min)
4. Executar smoke test de criação de chave PIX por telefone em ambiente de produção (Responsável: Rafael, Tech Lead | ~3 min)

## 4. MAINTENANCE WINDOW
Início: domingo, 02h. Duração máxima: 40 minutos. Critério de cancelamento: se a migração do passo 1 não concluir em até 15 minutos, o deploy é cancelado e o rollback é acionado.

## 5. SUCCESS CRITERIA
- Health check do `pix-service` retorna HTTP 200 por 5 minutos consecutivos
- Taxa de erro nas transações PIX abaixo de 0,1% na primeira hora após o deploy
```

## Critério de sucesso

- [ ] Cada passo tem pelo menos um responsável nomeado (pessoa ou papel, como "Tech Lead")
- [ ] Há validação intermediária após cada etapa crítica, como migração de banco de dados, reinicialização de serviço ou invalidação de cache
- [ ] A janela de manutenção está definida com horário, duração máxima e critério objetivo de cancelamento
- [ ] Os critérios de sucesso do deploy são observáveis e mensuráveis (ex: health check retorna HTTP 200, taxa de erro abaixo de 0,1% por 5 minutos)

## Boas práticas verificadas

- [ ] O plano prevê a notificação aos usuários antes do início da manutenção, quando aplicável
- [ ] Cada validação intermediária tem tempo máximo de espera e ação definida caso não passe (aguardar mais X minutos ou acionar rollback)
- [ ] O plano lista o contato de escalonamento para cada etapa crítica, não apenas o responsável técnico
- [ ] A ordem dos passos respeita dependências técnicas (banco antes da aplicação, migração antes do serviço que consome os novos campos)
