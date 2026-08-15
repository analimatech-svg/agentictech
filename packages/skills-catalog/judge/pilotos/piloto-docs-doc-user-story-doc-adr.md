# Piloto de Validação Executável — skills docs/doc-user-story e docs/doc-adr

**Data:** 2026-08-13 | **Contexto:** item 1 do plano de diferenciação das skills `docs/*` (mesma metodologia aplicada em `quality/best-practices` e `quality/security` na Fase 5 do plano de remediação do catálogo)

## O que este piloto fez

Segui o mesmo método já validado em `best-practices` e `security`: em vez de só ler o `SKILL.md`, executei o `Prompt base` de `doc-user-story` e de `doc-adr` ao pé da letra contra artefatos de teste reais, para descobrir se essas duas skills, que são das mais estruturais do catálogo (quase todo o resto do fluxo de documentação depende delas), aguentam a execução real ou escondem zonas cinzentas que só aparecem rodando de verdade.

## Resumo em linguagem simples

As duas skills acertam o caminho feliz (os `Exemplo prático` já existentes em ambas mostram isso). Mas a execução real deste piloto encontrou, em cada skill, uma lacuna do mesmo tipo já visto em `best-practices`/`security`: uma regra obrigatória e fechada (mínimo de cenários automatizáveis em `doc-user-story`, mínimo de duas alternativas em `doc-adr`) que não prevê uma saída honesta para quando a realidade do artefato não se encaixa na regra, forçando quem executa o prompt a inventar algo artificial só para preencher a estrutura. Em `doc-user-story`, isso aparece quando a história é grande por complexidade de regra de negócio (e não por múltiplas personas, canais ou cenários), forçando um split artificial que quebra o próprio valor da história. Em `doc-adr`, aparece quando só existe uma alternativa genuinamente viável por causa de uma restrição organizacional já fechada, forçando a invenção de uma alternativa de palha. As quatro correções propostas (duas por skill) são pontuais no `Prompt base`, sem redesenho estrutural.

---

## Artefato 1 (doc-user-story) — critério de aceite em fluxo de aprovação/revisão humana

**Input usado:**
- `persona`: Marina, gerente de operações de uma rede de clínicas veterinárias, 40 anos, responsável por aprovar reembolsos de fornecedores acima de R$ 2.000
- `funcionalidade`: aprovação de reembolso de fornecedor mediante análise da nota fiscal anexada
- `contexto_sistema`: o upload da nota fiscal já existe (US-030); a política financeira exige que Marina analise a nota fiscal antes de aprovar; não existe regra automatizável de validação de autenticidade da nota, a análise é humana
- `historias_relacionadas`: US-030

**Execução do prompt (ao pé da letra):**

## US-052: Aprovar reembolso de fornecedor após análise da nota fiscal

**Como** Marina, gerente de operações responsável por aprovar reembolsos de fornecedores acima de R$ 2.000, **quero** revisar a nota fiscal anexada e decidir se aprovo ou rejeito o reembolso, **para** garantir que só reembolsos legítimos sejam pagos, evitando fraude e prejuízo financeiro para a rede de clínicas.

```
Cenário 1: Aprovação de reembolso com nota fiscal validada por Marina
Dado que há uma solicitação de reembolso de R$ 3.500 com nota fiscal anexada aguardando análise de Marina
Quando Marina analisa a nota fiscal e clica em "Aprovar"
Então o sistema altera o status da solicitação para "Aprovado", registra o nome de Marina e o horário da aprovação, e libera o pagamento para processamento

Cenário 2: Nota fiscal com valor divergente do pedido de compra
Dado que a nota fiscal anexada registra R$ 5.000, mas o pedido de compra original registra R$ 3.500
Quando Marina abre a solicitação para análise
Então o sistema exibe o alerta "Divergência de valor: nota fiscal R$ 5.000 vs. pedido de compra R$ 3.500" acima do botão de aprovação e bloqueia o botão até que Marina confirme explicitamente a divergência
```

### Problema encontrado

O núcleo de valor desta história é justamente a análise humana subjetiva de Marina (ela decide se a nota é legítima). A regra do prompt ("Every 'Then' must be automatable without human judgment") não diz **como** escrever Gherkin para uma história cujo propósito é capturar exatamente esse julgamento. Segui o prompt ao pé da letra roteando o julgamento subjetivo para dentro do "Quando" (a ação que Marina toma) e mantendo o "Então" restrito ao estado objetivo e gravado pelo sistema (status, nome, horário, alerta calculado por comparação numérica). Isso funciona, mas é uma técnica que eu apliquei por conta própria, não uma instrução explícita do prompt.

Sem essa instrução explícita, um segundo executor do mesmo prompt, sobre o mesmo artefato, pode legitimamente cair no anti-padrão que a própria regra tenta proibir, por exemplo escrevendo:

❌ "Então o sistema deve reconhecer que a nota fiscal é legítima" (subjetivo, viola a regra, mas é a tentação natural para quem está descrevendo uma história cujo objetivo real é validação humana de legitimidade).

Duas pessoas seguindo o mesmo prompt ao pé da letra sobre o mesmo artefato podem produzir critérios de aceite estruturalmente diferentes (um Testable, outro não), o que é exatamente o tipo de inconsistência que um prompt bem calibrado deveria eliminar.

---

## Artefato 2 (doc-user-story) — história atomicamente complexa, sem multiplicidade de persona/canal/cenário

**Input usado:**
- `persona`: Roberto, contador responsável pelo fechamento fiscal mensal de uma rede de clínicas veterinárias, 52 anos, precisa que o cálculo de retenção esteja certo para não expor a empresa a multa da Receita Federal
- `funcionalidade`: cálculo automático da retenção de IR e INSS sobre notas fiscais de prestadores de serviço pessoa física, aplicando alíquotas progressivas por faixa e verificando o teto de contribuição do INSS acumulado no mês por prestador
- `contexto_sistema`: a legislação define 5 faixas de alíquota de IR, cada uma com parcela a deduzir própria; o INSS tem teto de contribuição que precisa somar todas as notas fiscais do prestador no mês corrente; o cálculo roda em um único canal (sistema interno de fechamento fiscal, sem app mobile) e é usado por um único perfil (o contador)

**Execução do prompt (ao pé da letra):**

- Estimativa: 8 pontos. Justificativa: 5 faixas de alíquota de IR com parcela a deduzir própria, mais verificação de teto de INSS acumulado entre múltiplas notas fiscais do mês, mais regra de arredondamento fiscal, aumentam a superfície de teste e implementação além do que uma única faixa cobriria.
- Regra do prompt: "If the estimate is 8 or XL: flag that the story may need to be split" e "BLOCKED if: the story scores ≥ 8 points and no split heuristic was applied or proposed."
- Aplicação das 3 heurísticas de split disponíveis:
  1. Duas personas distintas usando a mesma funcionalidade → não se aplica (só Roberto).
  2. Mesma funcionalidade em dois canais → não se aplica (só o sistema interno).
  3. Caminho feliz e exceção complexa com decisões técnicas diferentes → tecnicamente forçável (ex: "US-A: calcular IR na faixa padrão" / "US-B: tratar teto de INSS acumulado"), mas essa divisão quebra a propriedade "Valuable" do INVEST para as duas partes: uma história que calcula retenção de IR sem verificar o teto de INSS produz um número fiscal **errado** se entregue e usada isoladamente, o que é pior que não dividir, porque o próprio motivo de existir da história (fechamento fiscal sem risco de multa) fica comprometido por qualquer uma das duas metades isoladas.

### Problema encontrado

A regra de bloqueio ("≥ 8 pontos sem heurística de split = BLOCKED") não distingue entre dois tipos de "grande" que a heurística já reconhece implicitamente mas não nomeia: história grande por multiplicidade (persona, canal, cenário, que a divide bem) versus história grande por ramificação de regra de negócio interna a um único cálculo, onde qualquer corte produz pedaços que não são independentemente entregáveis com valor correto. Seguindo o prompt ao pé da letra, as únicas saídas são (a) forçar um split pela heurística de cenário mesmo sabendo que ele quebra o INVEST das partes resultantes, só para satisfazer a letra da regra, ou (b) travar a história sem caminho de saída, já que nenhuma das 3 heurísticas realmente se aplica. As duas saídas são ruins na prática: a primeira produz dois deliveries fiscalmente incorretos se usados isoladamente; a segunda trava o backlog sem alternativa.

---

## Artefato 1 (doc-adr) — decisão com apenas uma alternativa genuinamente viável

**Input usado:**
- `decisao`: usar PostgreSQL gerenciado (RDS) como banco de dados do novo módulo de auditoria de acessos
- `contexto`: a empresa tem contrato corporativo enterprise com a AWS que já inclui RDS PostgreSQL gerenciado para todos os times, com suporte 24/7 e compliance SOC2 já auditado pelo time de infosec; a política interna de infraestrutura proíbe provisionar qualquer banco fora do RDS já contratado, sem exceção
- `alternativas`: não há alternativa técnica real em avaliação, a decisão segue a política já fechada da empresa
- `restricoes`: política interna de infraestrutura proíbe bancos fora do RDS contratado; prazo de 2 semanas para entregar o módulo
- `numero_sequencial`: ADR-021
- `adrs_relacionados`: nenhum

**Execução do prompt (ao pé da letra):**

O Input da skill marca `alternativas` como obrigatório com "pelo menos duas opções", e o `Critério de sucesso` verifica "pelo menos duas alternativas... com prós e contras de cada uma". Seguindo isso ao pé da letra mesmo com um input que diz explicitamente que não há segunda alternativa real, fui obrigado a produzir:

```markdown
### Option 1: PostgreSQL gerenciado (RDS), já contratado
- Pros: já coberto pelo contrato enterprise, compliance SOC2 já auditado, nenhum custo adicional de licenciamento
- Cons: módulo de auditoria compete por recursos do mesmo cluster usado por outros times

### Option 2: MongoDB auto-hospedado
- Pros: modelo de documento flexível para logs de auditoria semi-estruturados
- Cons: fora da política de infraestrutura da empresa, exigiria aprovação de exceção de compliance, sem suporte 24/7 contratado
```

### Problema encontrado

A "Option 2" acima é uma alternativa de palha: ela é desqualificada pelas próprias restrições declaradas no input antes de qualquer avaliação real, e nunca foi de fato considerada, só existe para satisfazer a exigência formal de "pelo menos duas alternativas". Isso é o oposto do que um ADR deveria fazer: registrar honestamente como a decisão foi tomada. Um leitor futuro do ADR-021 vai ler que "MongoDB foi considerado" com prós e contras que parecem reais, quando na verdade nunca foi uma opção genuína, era uma política corporativa fechada de antemão. O `Anti-padrão ❌` que a própria skill já documenta ("apresentar a decisão já tomada como se fosse a única alternativa possível") existe para o caso onde alternativas reais existiam e foram omitidas por preguiça, mas não cobre o caso onde, de fato, só existe uma alternativa viável por uma restrição organizacional legítima e fora do escopo desta decisão.

---

## Artefato 2 (doc-adr) — correção textual pós-aceite sem mudança de decisão

**Input usado:** o próprio ADR-014 do `Exemplo prático` já existente na skill (fila assíncrona RabbitMQ para lembretes de sessão, Status: Accepted, referenciando ADR-009 como "o broker já adotado"). Duas semanas depois, o time descobre que essa citação está errada: a decisão real do ADR-009 foi adotar Kafka, não RabbitMQ, um erro de redação no texto original do ADR-014, não uma mudança de decisão. A decisão de usar RabbitMQ no ADR-014 continua correta, validada e em produção, seu contexto, alternativas, decisão e consequências continuam 100% válidos.

**Tentativa de execução (ao pé da letra):**

O `Anti-padrão ❌` da skill diz: "Editar um ADR já aceito para refletir um novo entendimento, sobrescrevendo o registro histórico." O `Comportamento correto ✅` é "criar um novo ADR que referencia e supera o anterior (`Superseded by ADR-NNN`)". A lista fechada de status do `Prompt base` é `Proposed | Accepted | Deprecated | Superseded by ADR-NNN`, sem opção intermediária.

Seguindo isso ao pé da letra, a única saída disponível seria criar ADR-022 só para corrigir a citação errada, e mudar o Status do ADR-014 para "Superseded by ADR-022".

### Problema encontrado

Isso é semanticamente incorreto e prejudica a própria rastreabilidade que a skill existe para proteger. "Superseded" no padrão Nygard sinaliza que a **decisão** foi substituída por outra decisão. Um leitor futuro vendo "ADR-014: Superseded by ADR-022" vai concluir, corretamente pela convenção, que a escolha de usar RabbitMQ foi revertida ou trocada, quando na realidade a decisão nunca mudou, só uma citação errada no texto foi corrigida. A skill não distingue entre "revisão que muda a decisão" (motivo genuíno para Superseded) e "correção de erro no texto que não muda a decisão" (não deveria acionar um sinal tão forte).

---

## Correções propostas (aplicáveis diretamente no Prompt base de cada skill)

### `doc-user-story`

1. **Técnica de roteamento de julgamento humano em "When"**, para histórias de aprovação/revisão: adicionar ao item 3 (ACCEPTANCE CRITERIA) — "For approval/review-type stories where the story's core value is a human judgment (e.g., a manager reviewing a document before approving), route the subjective judgment into the 'When' as the human's action, never into the 'Then'. The 'Then' verifies only the objective, recorded system state that results from that action (status change, timestamp, recorded actor, calculated alert), never the legitimacy or correctness of the human's judgment itself." com exemplo ❌/✅ baseado no Artefato 1.
2. **Válvula de escape na regra de split ≥8 pontos**: adicionar ao item 4 (SIZE ESTIMATE / SPLIT HEURISTICS) — "If none of the three heuristics produces a split where every resulting piece remains independently valuable and correct on its own (INVEST-compliant) — which is common when size comes from business-rule branching inside a single calculation domain rather than from persona/channel/scenario multiplicity — do not force a split. Instead, keep the story as one unit, name the specific source of complexity in the size rationale (e.g., number of business-rule branches that must all be correct together), and proceed without BLOCKED. Distinguish 'large because decomposition was never attempted' (should split) from 'large because the logic is atomic and indivisible' (should not split)." com exemplo ❌/✅ baseado no Artefato 2.

### `doc-adr`

3. **Exceção de alternativa única com restrição documentada**: adicionar à seção `## Alternatives Considered` do Prompt base — "If, after genuine analysis, only one alternative is actually viable because of a pre-existing hard constraint out of scope for this decision (an existing contract, a regulatory requirement, an already-approved organizational policy), do not fabricate a second option to satisfy the format. Instead, replace the two-option structure with a single subsection '### Why no real alternative exists' documenting the constraint, its source, and what would have to change organizationally for an alternative to become viable." com exemplo ❌/✅ baseado no Artefato 1.
4. **Status "Amended" para correções textuais que não mudam a decisão**: adicionar ao `Prompt base` — um quarto valor de status, `Amended`, usado apenas quando o texto do ADR precisa de correção (citação errada, erro de digitação, esclarecimento) mas a decisão documentada não mudou. Regra: "'Superseded by ADR-NNN' is reserved for cases where the DECISION itself is replaced by a different decision. When only the text needs correction without changing the decision, add an '## Amendment Log' section at the end of the existing ADR (date, what was corrected, why) instead of creating a new ADR or changing the Status away from Accepted." com exemplo ❌/✅ baseado no Artefato 2.

## Conclusão do piloto

O `Critério de sucesso` documentado em ambas as skills continua correto e verificável para o caminho feliz, os dois `Exemplo prático` já existentes seguem válidos. As quatro lacunas encontradas aqui são, de novo, variações da mesma categoria de problema já identificada em `best-practices` e `security`: uma regra fechada e obrigatória (mínimo de alternativas, bloqueio por pontuação, proibição de julgamento subjetivo, status fechado) sem válvula de escape para o caso real em que a estrutura padrão não se encaixa. Isso reforça que essa categoria de lacuna não é peculiaridade de skills de auditoria multi-critério (`best-practices`, `security`), mas aparece em qualquer skill que define regras binárias obrigatórias sobre artefatos do mundo real, incluindo as duas skills mais estruturais da categoria `docs/*`.

## Correções aplicadas

As quatro correções propostas foram aplicadas nos respectivos `Prompt base`:
1. `doc-user-story`: técnica de roteamento de julgamento humano para o "When" em histórias de aprovação/revisão, com exemplo ❌/✅ baseado no Artefato 1.
2. `doc-user-story`: válvula de escape na regra de split ≥8 pontos para complexidade atômica de regra de negócio, com exemplo ❌/✅ baseado no Artefato 2.
3. `doc-adr`: exceção de alternativa única com restrição documentada, com exemplo ❌/✅ baseado no Artefato 1.
4. `doc-adr`: novo status `Amended` e seção `Amendment Log` para correções textuais que não mudam a decisão, com exemplo ❌/✅ baseado no Artefato 2.

O `Critério de sucesso` de ambas as skills foi atualizado com itens novos cobrindo essas quatro regras.

## Reteste pós-correção

Reexecutei os dois prompts corrigidos contra os quatro artefatos originais deste piloto, sem alterar o input, só a versão do prompt.

**Artefato 1 (doc-user-story, Marina/nota fiscal):** o "Então" do Cenário 1 permanece objetivo (status, nome, horário) por instrução explícita agora, não mais por escolha própria de quem executa. Um segundo executor seguindo o prompt corrigido chega à mesma estrutura, porque a técnica de roteamento para o "Quando" deixou de ser implícita.

**Artefato 2 (doc-user-story, Roberto/IR e INSS):** a estimativa continua 8 pontos, mas a história não é mais bloqueada nem forçada a um split artificial. A justificativa de tamanho agora nomeia explicitamente a fonte de complexidade ("5 faixas de alíquota de IR com parcela a deduzir própria, mais verificação de teto de INSS acumulado entre notas fiscais do mês, todas precisam estar corretas juntas para o número fiscal ser válido") e a história segue como unidade única, sem BLOCKED.

**Artefato 1 (doc-adr, RDS/auditoria):** a seção de alternativas agora usa a subseção "Por que não existe alternativa real", documentando a política de infraestrutura da AWS/RDS como a restrição que elimina qualquer outra opção, em vez de listar MongoDB como se tivesse sido genuinamente avaliado.

**Artefato 2 (doc-adr, ADR-014/citação errada):** o ADR-014 permanece com Status: Accepted. A correção da citação (ADR-009 é Kafka, não RabbitMQ) agora entra em uma seção "## Amendment Log" no final do próprio ADR-014, sem criar ADR-022 nem sinalizar "Superseded", preservando a leitura correta de que a decisão de usar RabbitMQ nunca mudou.

Os quatro problemas identificados na execução original deste piloto foram resolvidos pelas correções aplicadas, sem necessidade de mudança estrutural adicional em nenhuma das duas skills. Piloto de validação executável em `doc-user-story` e `doc-adr` encerrado.
