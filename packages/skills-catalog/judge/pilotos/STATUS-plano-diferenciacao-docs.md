# Status — Plano de Diferenciação das Skills `docs/*`

**Última atualização:** 2026-08-14 | **Pausa solicitada pelo usuário para retomar o site público do MaestroAI-Tech.** Este arquivo existe só para não perder o fio da meada quando o trabalho técnico no catálogo for retomado.

## Resumo em linguagem simples

O plano tem 4 itens. Os itens 1 e 2 estão concluídos e verificados por execução real (não só leitura do `SKILL.md`). Os itens 3 e 4 ainda não foram iniciados, nem formalizados em nenhum arquivo do repositório antes deste. Eles aparecem aqui como entendimento acumulado ao longo das sessões anteriores, não como um documento de plano oficial que já existisse no repo, então tratem a redação deles como ponto de partida a confirmar na próxima sessão, não como escopo fechado.

## Itens do plano

| # | Item | Status | Artefato |
|---|---|---|---|
| 1 | Validação executável de `doc-user-story` e `doc-adr`: cada um tinha uma regra fechada (mínimo de cenários automatizáveis / mínimo de duas alternativas) sem saída honesta para quando o artefato real não se encaixa na regra, forçando invenção artificial. Corrigido no `Prompt base` das duas skills. | ✅ Concluído (2026-08-13) | `judge/pilotos/piloto-docs-doc-user-story-doc-adr.md` |
| 2 | Grafo de referências cruzadas entre as 44 skills do catálogo: script determinístico (`scripts/validar_referencias_cruzadas.py`) que confere se toda menção a outra skill (via frase-gatilho ou crase) resolve para um slug real no registro. Resultado: 0 referências quebradas, 0 divergências de nome, 81 referências válidas. Achado adicional (`doc-changelog` citando `doc-release-notes` de forma vaga com "se existir") corrigido e reverificado. | ✅ Concluído e reverificado (2026-08-14) | `judge/pilotos/piloto-grafo-referencias.md` + `scripts/validar_referencias_cruzadas.py` (executável a qualquer momento, sem custo de LLM, como teste de regressão) |
| 3 | Formalizar os dois padrões já validados em `quality/best-practices`, `quality/security` e nos pilotos 1 e 2 (regra de consolidação por causa-raiz + regra de N/A/escape-hatch honesto) como lint reutilizável, aplicável de forma sistemática às ~30 skills de `docs/*` que ainda não passaram por esse tipo de auditoria. | ⏸️ Não iniciado | Nenhum ainda |
| 4 | Detecção de drift entre o que a skill promete no `Critério de sucesso` e o que ela de fato produz na prática, com um loop de calibração real-vs-previsto ao longo do tempo. | ⏸️ Não iniciado | Nenhum ainda |

## Contexto relacionado (plano diferente, já encerrado)

A "Fase 5 do plano de remediação do catálogo" (`piloto-fase5-best-practices.md`, `piloto-fase5-security.md`) é um plano separado, já concluído antes deste, que validou `quality/best-practices` e `quality/security` com o mesmo método de execução real. É a origem das duas regras (causa-raiz + N/A) que o item 3 acima propõe generalizar para `docs/*`.

## Onde retomar

Ao voltar para este trabalho:
1. Confirmar com o usuário se os itens 3 e 4 acima são de fato os próximos do plano, ou se a prioridade mudou.
2. Se confirmado o item 3: levantar a lista real das skills de `docs/*` que ainda não passaram por piloto de execução (hoje só `doc-user-story`, `doc-adr`, `doc-changelog` tiveram algum nível de verificação), decidir se a auditoria formal roda por amostragem ou por skill.
3. Nenhuma decisão de arquitetura de lint foi tomada ainda (onde vive o lint, como ele é acionado, se é script Python como o do item 2 ou outra abordagem).
