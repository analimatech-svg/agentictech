# Skill: Postmortem sem Culpa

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
- Include an explicit "What worked well" section to reinforce positive behaviors and responses.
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

## Critério de sucesso

- [ ] A causa raiz chega ao nível de processo, sistema ou fator organizacional, sem apontar responsabilidade individual
- [ ] Cada ação corretiva tem responsável nomeado (pelo papel) e prazo definido com data
- [ ] A seção "O que funcionou bem" está presente e contém pelo menos dois pontos positivos concretos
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
