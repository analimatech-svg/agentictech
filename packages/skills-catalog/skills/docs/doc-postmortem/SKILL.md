---
name: doc-postmortem
description: Gera um postmortem sem culpa a partir de um incidente, com linha do tempo, impacto medido, causa raiz pelo método dos 5 Porquês separada explicitamente entre "Confirmado" (com evidência direta como log, curl, consulta a banco ou código-fonte) e "Hipótese mais provável, não a única possível", ações corretivas com responsável e prazo, e o que funcionou bem durante a resposta. Use na fase de Monitor logo após a resolução de um incidente, quando houver `linha_do_tempo`, `impacto_medido` e `acoes_tomadas` disponíveis, para documentar o que aconteceu sem apontar responsabilidade individual. Também aciona em 'postmortem', 'análise de incidente', 'causa raiz', '5 porquês', 'blameless'. NÃO use para retrospectiva de sprint (isso é doc-retrospective, que cobre cadência de time e processo, não falha de sistema) nem para o plano de reversão em si (doc-rollback-plan).
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: 1.1.0
---

# Skill: Postmortem sem Culpa

## Quando usar

- Na fase de Monitor, logo após a resolução de um incidente, quando já houver linha do tempo, impacto medido e ações tomadas disponíveis.
- Para documentar o que aconteceu sem apontar responsabilidade individual, separando causa raiz confirmada de hipótese provável.
- Também aciona em pedidos como "postmortem", "análise de incidente", "causa raiz", "5 porquês" ou "blameless".

## Quando NÃO usar

- Para retrospectiva de sprint (use doc-retrospective, que cobre cadência de time e processo, não falha de sistema).
- Para o plano de reversão em si (use doc-rollback-plan).

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Monitor |
| Categoria | docs |
| Nível mínimo Maestro | Regente |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 1.1.0 |

## Objetivo

Gerar um postmortem sem culpa a partir de um incidente, documentando a linha do tempo, o impacto nos usuários, a causa raiz identificada pelo método dos 5 Porquês, as ações corretivas com responsável e prazo, e o que funcionou bem durante a resposta ao incidente. Toda causa raiz apresentada é explicitamente separada entre o que tem evidência direta (Confirmado) e o que é a explicação mais plausível ainda sem prova direta (Hipótese mais provável, não a única possível), para impedir que uma teoria vire fato só porque soa razoável.

## Input

| Campo | Obrigatório | Descrição |
|---|---|---|
| linha_do_tempo | Sim | Sequência de eventos desde a detecção até a resolução, com horários e, para cada evento, o método de confirmação usado (log de produção, curl/requisição real, consulta a banco, print do sistema, documentação oficial checada para o caso, código-fonte lido diretamente, ou inferência/suposição) |
| impacto_medido | Sim | Número de usuários afetados, funcionalidades indisponíveis e duração total |
| logs_relevantes | Não | Trechos de logs ou métricas que sustentam a análise de causa raiz |
| acoes_tomadas | Sim | Ações executadas durante o incidente e quem as executou |
| acoes_corretivas | Sim | Lista de melhorias planejadas com responsável nomeado e prazo definido |

## Output

- **Formato:** Markdown
- **Arquivo sugerido:** `docs/postmortem-{AAAA-MM-DD}-{slug-incidente}.md`
- **Campos obrigatórios:** resumo executivo, linha do tempo (com método de confirmação por evento), impacto, análise de causa raiz (5 Porquês) separada em duas subseções sempre presentes ("Confirmado" e "Hipótese mais provável, não a única possível"), o que funcionou bem, ações corretivas com responsável e prazo, perguntas em aberto

## Prompt base

```
You are a specialized AI assistant for software documentation.
Generate a blameless postmortem document based on the provided context.

Rules:
- Never assign blame to individuals. Root cause analysis must reach the level of process, system design, tooling, or organizational factors.
- Use the 5 Whys method to drill down to the root cause. Each "why" must be answered with evidence, not assumption.
- Every causal claim must be explicitly labeled as either "Confirmado" or "Hipótese mais provável, não a única possível". Never present a hypothesis with the same confidence as a confirmed fact.
  - Accepted evidence for "Confirmado": production log read directly, real curl/request response, database query, screenshot of the system itself, official documentation checked specifically for this case, source code read directly.
  - Never accepted as confirmation, must be labeled "Hipótese": "this usually happens", general knowledge about the tool without checking the specific documentation for this case, "what tends to happen" in other projects or other times, assumption based on prior experience without new evidence.
  - If nothing has direct evidence yet, the "Confirmado" subsection must say so explicitly ("nenhuma causa confirmada ainda") instead of being silently omitted or filled with disguised hypothesis.
  - For each hypothesis, state what would be needed to turn it into a confirmed fact. If confirmation depends on something out of reach (another account, another team, third-party tool without access), say so directly.
- Include an explicit "What worked well" section to reinforce positive behaviors and responses. MINIMUM-POSITIVES EXCEPTION: aim for at least two concrete positive points, but do not fabricate a second one to hit the count. If honest review of the incident response surfaces only one genuine positive point, or none at all, state that directly instead of inventing generic praise ("the team communicated well") without a concrete basis. When fewer than two are found, add one sentence naming what would need to happen next time to have something more to point to.
- Every corrective action must have: a named owner (role, not just a name), a defined deadline, and a measurable outcome.
- Tone: factual, neutral, constructive. No judgment language.
- Structure: Executive summary, Timeline (with confirmation method per event), Impact, Root cause analysis (5 Whys) split into two always-present subsections ("Confirmado" and "Hipótese mais provável, não a única possível"), What worked well, Corrective actions, Open questions.

Context:
- Timeline: {linha_do_tempo}
- Measured impact: {impacto_medido}
- Relevant logs: {logs_relevantes}
- Actions taken during incident: {acoes_tomadas}
- Planned corrective actions: {acoes_corretivas}

Language: Brazilian Portuguese
```

## Anti-padrões

**Anti-padrão ❌:** Atribuir a causa raiz a uma pessoa específica, como "o desenvolvedor esqueceu de rodar a migração", em vez de investigar por que o processo permitiu esse esquecimento.
**Comportamento correto ✅:** Elevar a causa raiz ao nível de processo, sistema ou fator organizacional, como "a esteira de deploy não bloqueia releases sem migração aplicada", conforme exige a regra de blameless do Prompt base.

**Anti-padrão ❌:** Apresentar uma hipótese plausível como se fosse fato confirmado, por exemplo "provavelmente foi um vazamento de memória", sem log, consulta a banco ou outra evidência direta que sustente a afirmação.
**Comportamento correto ✅:** Rotular explicitamente cada causa como "Confirmado" (com evidência direta) ou "Hipótese mais provável, não a única possível", e declarar "nenhuma causa confirmada ainda" quando não houver evidência suficiente.

**Anti-padrão ❌:** Listar ação corretiva vaga, como "melhorar o monitoramento", sem responsável nomeado nem prazo definido, tornando a ação inrastreável.
**Comportamento correto ✅:** Cada ação corretiva com responsável nomeado pelo papel e prazo com data definida, como especificado nos campos obrigatórios do documento.

**Anti-padrão ❌:** Preencher a seção "O que funcionou bem" com elogio genérico sem base concreta, como "a comunicação foi boa", só para atingir dois pontos, quando a resposta ao incidente não teve, na prática, nada de destacável.
**Comportamento correto ✅:** Quando a resposta ao incidente genuinamente não produziu dois pontos positivos concretos, registrar honestamente o que foi encontrado, mesmo que seja apenas um ponto ou nenhum, em vez de fabricar elogio vazio.

## Exemplo prático

**Contexto:** um SaaS de agendamento de serviços sofreu uma indisponibilidade de 38 minutos no envio de lembretes por WhatsApp e precisa de um postmortem sem culpa para registrar o ocorrido.

**Input de exemplo:**
- `linha_do_tempo`: "14:02 alerta de erro 5xx disparado, confirmado por log de produção; 14:07 identificado esgotamento do pool de conexões com o provedor de WhatsApp, confirmado por consulta ao painel do provedor; 14:40 serviço restaurado após reinício do worker"
- `impacto_medido`: "1.850 lembretes não enviados, funcionalidade de notificação indisponível por 38 minutos"
- `acoes_tomadas`: "Time de plataforma reiniciou o worker de filas às 14:35, executado por Bruno Alves"
- `acoes_corretivas`: "Aumentar o pool de conexões e adicionar alerta de saturação"

**Trecho do output esperado:**
```
## Análise de causa raiz (5 Porquês)

Confirmado: o worker de envio de lembretes esgotou o pool de conexões com o provedor de WhatsApp às 14:07, confirmado por consulta ao painel do provedor às 14:09.

Hipótese mais provável, não a única possível: o aumento de agendamentos simultâneos no horário de pico pode ter elevado a demanda de envio acima da capacidade configurada do pool. Para confirmar, seria necessário comparar o volume de agendamentos desse dia com a média histórica, dado ainda não levantado.

## Ações corretivas

| Ação | Responsável | Prazo |
|---|---|---|
| Aumentar o pool de conexões do worker de 20 para 60 | Tech Lead de Plataforma | 20/08/2026 |
| Criar alerta de saturação do pool acima de 80% de uso | Time de Observabilidade | 25/08/2026 |
```

## Critério de sucesso

- [ ] A causa raiz chega ao nível de processo, sistema ou fator organizacional, sem apontar responsabilidade individual
- [ ] Cada ação corretiva tem responsável nomeado (pelo papel) e prazo definido com data
- [ ] A seção "O que funcionou bem" está presente e contém pelo menos dois pontos positivos concretos, OU, quando a resposta ao incidente genuinamente não produziu dois pontos positivos concretos, a seção documenta honestamente o que foi encontrado (um ponto, ou nenhum) em vez de inflar com elogio genérico sem base
- [ ] Os 5 Porquês estão encadeados com evidências, não com suposições
- [ ] Toda afirmação de causa raiz está rotulada explicitamente como "Confirmado" ou "Hipótese mais provável, não a única possível", nunca misturada sem essa distinção. Se nada foi confirmado ainda, a seção "Confirmado" diz isso às claras ("nenhuma causa confirmada ainda") em vez de ser omitida ou preenchida com hipótese disfarçada
- [ ] O documento pode ser compartilhado com toda a organização sem constrangimento para nenhuma pessoa

## Boas práticas verificadas

- [ ] Linguagem neutra e factual em todo o documento, sem adjetivos de julgamento
- [ ] Linha do tempo com horários precisos, método de confirmação por evento e atribuição de eventos ao sistema ou processo (não à pessoa)
- [ ] Impacto quantificado: número de usuários, tempo de indisponibilidade, transações afetadas
- [ ] Causa raiz sustentada por evidência de log, métrica, curl, consulta a banco, print ou documentação oficial checada para o caso, nunca por "costuma ser isso" ou conhecimento geral não verificado
- [ ] Nenhuma hipótese é apresentada com o mesmo nível de confiança de um fato confirmado. Frases como "provavelmente foi", "deve ter sido" ou "certamente" nunca aparecem descrevendo uma causa na seção "Confirmado"
- [ ] Ações corretivas organizadas em tabela com responsável, prazo e critério de conclusão
