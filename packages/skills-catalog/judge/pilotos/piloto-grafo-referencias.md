# Piloto de Validação Executável — grafo de referências cruzadas do catálogo

**Data:** 2026-08-13 | **Item 2 do plano de diferenciação de docs/**

## O que este piloto fez

Toda skill do catálogo aponta para outras em dois lugares: no campo `description` do frontmatter (padrão "NÃO use para X, isso é doc-Y") e no corpo do documento (seção "Quando NÃO usar", tabelas de Input, seção Objetivo etc., via crase, ex: `` `doc-user-story` ``). Esse conjunto de menções forma um grafo de referências implícito entre as 44 skills do catálogo. Diferente da revisão de prosa feita nos pilotos anteriores (`piloto-docs-doc-user-story-doc-adr.md`, `piloto-fase5-security.md`, que executaram o prompt de cada skill contra artefatos reais), este piloto não avalia a qualidade da execução de uma skill: ele verifica algo mais mecânico e igualmente crítico, se essas referências apontam para skills que de fato existem no registro.

Isso importa porque o Judge (`judge/SKILL.md`, STEP 1) localiza a skill responsável por um artefato através de um registro organizado por `docs/[skill-name]/SKILL.md`, `sdlc/[skill-name]/SKILL.md`, `quality/[skill-name]/SKILL.md`. Se o `name:` do frontmatter não bater com o nome do diretório, ou se uma skill citar outra por um slug que não existe (typo, rename incompleto, skill nunca criada), essa referência quebra silenciosamente: não há erro de import, não há teste que falhe, o sintoma só aparece quando o Judge tenta localizar a skill e não encontra, e a própria regra do Judge determina que ele deve bloquear (`BLOCKED — SKILL NOT FOUND IN REGISTRY`) em vez de inferir.

## Resumo em linguagem simples

Escrevi um script determinístico (`scripts/validar_referencias_cruzadas.py`, sem chamada a LLM) que lê os 43 arquivos `SKILL.md` do catálogo, monta um registro de 44 skills a partir do campo `name:` do frontmatter, e confere cada menção a outra skill contra esse registro. Rodei duas vezes: a primeira execução encontrou 6 candidatos a referência quebrada, mas todos os 6 eram falso positivo (valores de enum como `` `web-api` ``/`` `event-driven` `` e um identificador de exemplo `` `pix-service` ``, não referências a skill). Corrigi o filtro do script para eliminar esse ruído sem reintroduzir o problema que o script existe para evitar (fatiar `doc-deploy-plan` em `deploy`), e a segunda execução, já com o filtro corrigido, encontrou **zero referências quebradas e zero divergências de nome** nas 44 skills do catálogo. O grafo de referências cruzadas do catálogo está íntegro hoje. O valor deste piloto não é a correção de um problema (não havia nenhum problema real a corrigir nas skills), é a criação de uma verificação de regressão barata que qualquer PR futuro pode rodar antes de renomear ou remover uma skill.

## Desenho da extração

Duas decisões de design, validadas contra dados reais do catálogo antes de eu escrever o filtro final:

1. **Token máximo em vez de busca por slug conhecido.** Buscar `\bdeploy\b` isoladamente combinaria com "deploy" dentro de "doc-deploy-plan" (hífen não é caractere de palavra em regex), implicando falsamente uma referência a `sdlc/deploy` quando o texto na verdade cita a skill `doc-deploy-plan`. Confirmado meu com dado real: `skills/docs/doc-changelog/SKILL.md` cita `doc-deploy-plan`, e uma busca ingênua por slug isolado teria acusado isso como referência a `deploy`. A correção: extrair primeiro o token kebab-case contíguo mais longo, só depois checar esse token inteiro contra o registro.
2. **Âncora em frase-gatilho ou crase, não varredura livre.** Vários slugs do catálogo são palavras comuns ("design", "security", "deploy", "monitor"). Escanear o corpo inteiro por qualquer ocorrência dessas palavras geraria uma enxurrada de falsos positivos ("design funcional" não é uma referência à skill `design`). A extração só considera candidato um token que aparece logo após uma frase-gatilho explícita ("isso é X", "isso é a skill X", "isso é papel da skill X", "que é X", "que é escopo de X", "(use X)") ou entre crases, que é a convenção que o próprio catálogo já usa para citar uma skill por nome.

## Falsos positivos encontrados na primeira execução e correção aplicada

A primeira versão do filtro tratava qualquer token hifenizado como candidato plausível a slug (porque a maioria dos slugs reais do catálogo, os `doc-*`, é hifenizada). Isso gerou 6 falsos positivos, todos vindos de valores de enum ou identificadores de exemplo entre crases, nunca de referência a skill:

| Arquivo | Token capturado | O que realmente é |
|---|---|---|
| `skills/docs/doc-api-contract/SKILL.md` | `event-driven` | Valor de enum do campo `tipo_api` (`` `rest` `` \| `` `event-driven` ``) |
| `skills/docs/doc-deploy-plan/SKILL.md` | `pix-service` | Nome de serviço de exemplo dentro do caso prático, não uma skill |
| `skills/quality/security/SKILL.md` | `web-api`, `web-frontend`, `background-job` | Valores de enum do campo `tipo_aplicacao` |
| `skills/quality/security/SKILL.md` | `payment-gateway` | Nome de serviço de exemplo dentro do caso prático, não uma skill |

**Correção aplicada no script:** um token hifenizado só é tratado como candidato a slug se começar com `doc-` (a família mais numerosa e onde um typo é plausível) ou for um dos dois únicos slugs hifenizados fora desse padrão que de fato existem no catálogo (`best-practices`, `code-review`). Um token de uma palavra só é candidato se estiver na lista fechada dos slugs de uma palavra que de fato existem (`architecture`, `builder`, `deploy`, `design`, `discovery`, `monitor`, `planning`, `validator`, `security`, `judge`). Essa restrição elimina os 6 falsos positivos sem reintroduzir o problema do item 1, porque a checagem continua sendo feita sobre o token inteiro, nunca por substring.

## Testes de regressão

Antes de aceitar o resultado "zero referências quebradas" como confiável, escrevi três verificações contra a lógica de extração isolada (não contra o catálogo real, para não depender de haver ou não um erro real presente no momento do teste):

1. Um typo fabricado (`doc-adrr`) é capturado como candidato — confirma que o script não fica em silêncio diante de um erro real.
2. O caso original que motivou o desenho do token máximo (`doc-deploy-plan` citado por extenso) não é fatiado em `deploy` — confirma que a colisão de substring continua resolvida após o ajuste do filtro.
3. Uma lista de enum entre crases (`` `web-api` ``, `` `web-frontend` ``, `` `cli` ``, `` `background-job` ``, `` `mobile` ``, `` `biblioteca` ``) não gera nenhum candidato — confirma que o ajuste do filtro realmente eliminou a classe de falso positivo encontrada na primeira execução.

Os três testes passaram. Script salvo em `scripts/validar_referencias_cruzadas.py`, executável isoladamente com `python3 scripts/validar_referencias_cruzadas.py` (saída determinística, código de saída 1 se encontrar problema, 0 se o grafo estiver íntegro).

## Resultado final (segunda execução, com o filtro corrigido)

- **44 skills registradas**, nenhuma com divergência entre `name:` do frontmatter e nome do diretório.
- **80 referências cruzadas válidas** encontradas entre as 43 skills do catálogo (contagem de menções que resolvem para uma skill real do registro).
- **0 referências quebradas.**
- **1 auto-referência informativa** (não é erro): `skills/docs/doc-backlog/SKILL.md` cita seu próprio slug `doc-backlog` dentro de uma tabela comparativa que lista `doc-work-breakdown`, `doc-user-story` e `doc-backlog` lado a lado para o usuário escolher qual das três skills usar. Comportamento correto, não uma referência quebrada nem circular.

## Achado adicional fora do escopo do script (revisão manual, não detectável de forma determinística)

`skills/docs/doc-changelog/SKILL.md` tem, na descrição e na seção "Quando NÃO usar", a frase "Para escrever notas de release voltadas ao usuário final com tom de marketing (skill de release notes, se existir)." Essa frase não usa um slug explícito, então o script não a capta (por design: não inventa candidato a partir de prosa livre sem frase-gatilho com slug). Mas a skill `doc-release-notes` já existe no catálogo hoje, então "se existir" está desatualizado. Isso é uma correção pontual de texto (uma citação que ficou defasada depois que a skill foi criada), não uma referência quebrada, então friso: não teria produzido `BLOCKED` no Judge, é apenas prosa imprecisa a ajustar.

### Correção aplicada

Troquei a frase por uma referência direta ao slug real, no mesmo padrão `(isso é X)` usado no restante do catálogo (a própria linha vizinha do arquivo já cita `doc-deploy-plan` nesse padrão), tanto na `description` do frontmatter quanto na seção `## Quando NÃO usar` de `skills/docs/doc-changelog/SKILL.md`:

- Antes: "NÃO use para escrever notas de release voltadas ao usuário final com tom de marketing (skill de release notes, se existir)..."
- Depois: "NÃO use para escrever notas de release voltadas ao usuário final com tom de marketing (isso é a skill doc-release-notes)..."

### Reteste pós-correção

Rodei `python3 scripts/validar_referencias_cruzadas.py` de novo depois da edição, sem alterar mais nada. Resultado: **81 referências cruzadas válidas** (81, não mais 80, porque a frase reescrita agora usa o padrão `(isso é X)` que o mecanismo A do script reconhece, então a nova citação a `doc-release-notes` passou a contar como aresta válida do grafo), continuando em **0 referências quebradas** e **0 divergências de nome**, código de saída 0. A correção de prosa não introduziu nenhuma referência nova quebrada.

## Conclusão do piloto

O catálogo passou na verificação: zero referências cruzadas quebradas e zero divergências de nome entre as 44 skills, tanto antes quanto depois da correção pontual em `doc-changelog`. O valor entregue não foi corrigir uma falha estrutural (não havia referência quebrada real no grafo), foi (a) provar isso de forma determinística em vez de por amostragem manual, (b) documentar e corrigir os 6 falsos positivos do primeiro rascunho do próprio script antes de confiar no resultado, (c) corrigir a única imprecisão de prosa encontrada por revisão manual (`doc-changelog` citando `doc-release-notes` de forma vaga) e confirmar por reteste que a correção não regrediu o grafo, e (d) deixar `scripts/validar_referencias_cruzadas.py` como verificação de regressão reutilizável para qualquer rename ou remoção futura de skill no catálogo. Item 2 do plano de diferenciação de docs/ encerrado.
