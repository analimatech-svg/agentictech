---
name: doc-runbook
description: Gera um runbook operacional para uma tarefa recorrente, com propósito, pré-requisitos, passos numerados com comando exato e saída esperada em cada etapa, critérios de decisão objetivos e contatos de escalonamento com nome, canal e horário, de forma que qualquer membro do time consiga executar a tarefa sem conhecimento prévio do sistema. Use na fase de Monitor quando houver `tarefa_operacional`, `stack_infra` e `contatos_escalonamento` definidos, para documentar rotinas como backup, restart de serviço ou deploy manual. Também aciona em 'runbook operacional', 'procedimento operacional', 'passo a passo de operação', 'documentar tarefa recorrente'. NÃO use especificamente para o procedimento de reversão de um deploy com falha (isso é doc-rollback-plan, mais específico) nem para analisar um incidente já ocorrido, que é doc-postmortem.
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: 1.0.0
---

# Skill: Runbook Operacional

## Quando usar

- Na fase de Monitor, quando houver a tarefa operacional, a stack de infraestrutura e os contatos de escalonamento definidos, para documentar rotinas como backup, restart de serviço ou deploy manual.
- Também aciona em pedidos como "runbook operacional", "procedimento operacional", "passo a passo de operação" ou "documentar tarefa recorrente".

## Quando NÃO usar

- Especificamente para o procedimento de reversão de um deploy com falha (use doc-rollback-plan, mais específico).
- Para analisar um incidente já ocorrido (use doc-postmortem).

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Monitor |
| Categoria | docs |
| Nível mínimo Maestro | Regente |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 1.0.0 |

## Objetivo

Gerar um runbook operacional para uma tarefa recorrente, com passos detalhados, comandos prontos para execução, saídas esperadas em cada etapa, critérios de decisão objetivos e contatos de escalonamento, para que qualquer membro do time consiga executar a tarefa sem conhecimento prévio do sistema.

## Input

| Campo | Obrigatório | Descrição |
|---|---|---|
| tarefa_operacional | Sim | Nome e descrição da tarefa a documentar (ex: rotina de backup, restart de serviço, deploy manual) |
| stack_infra | Sim | Tecnologias e ferramentas envolvidas (ex: AWS, Kubernetes, PostgreSQL, Bash) |
| historico_execucoes | Não | Registros de execuções anteriores, incluindo erros conhecidos e soluções aplicadas |
| contatos_escalonamento | Sim | Nome, função, canal de contato e horário de disponibilidade de cada responsável |
| pre_requisitos | Não | Acessos, permissões e ferramentas necessárias antes de iniciar a tarefa |

## Output

- **Formato:** Markdown
- **Arquivo sugerido:** `docs/runbook-{slug-da-tarefa}.md`
- **Campos obrigatórios:** propósito, quando usar, pré-requisitos, passos com comandos e saídas esperadas, decisões com critério objetivo, contatos de escalonamento com horário

## Prompt base

```
You are a specialized AI assistant for software documentation.
Generate an operational runbook based on the provided context.

Rules:
- The runbook must be executable by any team member with no prior knowledge of the system.
- Each step must include: the action to perform, the exact command or UI interaction, and the expected output.
- Every decision point must have an objective criterion (e.g., "if exit code is non-zero, go to step X" — never "evaluate if necessary").
- Escalation contacts must include name, role, communication channel, and availability hours.
- Structure: Purpose, When to use, Prerequisites, Step-by-step (numbered), Common errors and solutions, Escalation contacts.

Context:
- Task: {tarefa_operacional}
- Infrastructure stack: {stack_infra}
- Previous execution history: {historico_execucoes}
- Escalation contacts: {contatos_escalonamento}
- Prerequisites: {pre_requisitos}

Language: Brazilian Portuguese
```

## Anti-padrões

**Anti-padrão ❌:** Descrever um passo como "reiniciar o serviço se necessário", sem o comando exato nem a saída esperada, obrigando quem executa a adivinhar o que fazer.
**Comportamento correto ✅:** Especificar a ação, o comando exato ou interação de interface e a saída esperada em cada passo, como exige a estrutura numerada do runbook.

**Anti-padrão ❌:** Deixar um ponto de decisão com critério subjetivo, como "avalie se necessário reiniciar o banco antes de continuar".
**Comportamento correto ✅:** Definir critério objetivo e mensurável para cada decisão, como "se o código de saída for diferente de zero, ir para o passo 5".

**Anti-padrão ❌:** Listar contato de escalonamento apenas com o nome, sem canal de comunicação nem horário de disponibilidade, deixando quem executa sem saber como ou quando acionar.
**Comportamento correto ✅:** Registrar cada contato de escalonamento com nome, papel, canal de contato e horário de disponibilidade, em tabela.

## Exemplo prático

**Contexto:** o time de operações de um aplicativo de edição de fotos por IA precisa de um runbook para o restart manual do worker que processa a fila de renderização quando ela trava.

**Input de exemplo:**
- `tarefa_operacional`: "Restart do worker de renderização de imagens quando a fila SQS ultrapassa 500 mensagens pendentes por mais de 10 minutos"
- `stack_infra`: "AWS ECS, SQS, Redis para cache de sessão"
- `contatos_escalonamento`: "Diego Prado, SRE, Slack #incidentes, disponível das 9h às 18h"
- `pre_requisitos`: "Acesso ao console AWS com permissão ecs:UpdateService"

**Trecho do output esperado:**
```
## Passo a passo

1. Verificar o tamanho da fila: aws sqs get-queue-attributes --queue-url <url> --attribute-names ApproximateNumberOfMessages. Saída esperada: um número. Se maior que 500, prosseguir.
2. Reiniciar o serviço no ECS: aws ecs update-service --cluster producao --service worker-renderizacao --force-new-deployment. Saída esperada: JSON confirmando o novo deployment com status PRIMARY.
3. Se o código de saída do comando for diferente de zero, ir para o passo 5, escalonamento.

## Contatos de escalonamento

| Nome | Papel | Canal | Horário |
|---|---|---|---|
| Diego Prado | SRE | Slack #incidentes | 9h às 18h |
```

## Critério de sucesso

- [ ] Qualquer membro do time consegue executar a tarefa do início ao fim sem consultar outra pessoa
- [ ] Cada passo tem o comando exato ou a ação de interface a realizar, e a saída esperada ao final
- [ ] Cada decisão tem critério objetivo e mensurável (sem "avalie se necessário" ou "conforme o caso")
- [ ] Contatos de escalonamento incluem nome, canal e horário de disponibilidade
- [ ] Erros conhecidos têm solução documentada com passo a passo

## Boas práticas verificadas

- [ ] Propósito e contexto da tarefa explicados no início do documento
- [ ] Pré-requisitos listados antes do primeiro passo (acessos, permissões, ferramentas)
- [ ] Comandos em bloco de código com linguagem especificada (bash, sql, etc.)
- [ ] Saída esperada descrita logo após cada comando
- [ ] Seção de erros frequentes com sintoma, causa provável e solução
- [ ] Contatos de escalonamento em tabela com disponibilidade horária
