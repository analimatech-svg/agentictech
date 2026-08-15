# Piloto de Validação Executável — skill quality/best-practices

**Data:** 2026-08-13 | **Fase:** 5 do plano de remediação do catálogo

## O que este piloto fez

Em vez de apenas ler o `SKILL.md` de `quality/best-practices`, executei o prompt dele de fato contra dois artefatos reais, seguindo a instrução ao pé da letra (7 princípios, score 0 a 10, veredicto por regra objetiva). O objetivo era descobrir se o critério de sucesso documentado é realmente verificável na prática, ou se existem zonas cinzentas que só aparecem quando alguém roda a auditoria de verdade.

## Resumo em linguagem simples

A skill funciona bem no caminho feliz (o `Exemplo prático` já existente mostra isso), mas a execução real deste piloto expôs dois problemas concretos que não apareciam na leitura estática do arquivo: uma mesma violação de código pode ser contada em três princípios diferentes ao mesmo tempo, inflando artificialmente o relatório, e a skill não tem uma saída para quando um princípio simplesmente não se aplica ao artefato avaliado, o que obriga a inventar uma nota sem critério. Os dois problemas têm correção pontual no `Prompt base`, sem precisar redesenhar a skill.

---

## Artefato 1 — código com violação de fronteira difusa

**Input usado:**
- `artefato`: caso de uso `AgendarConsultaUseCase` de uma clínica veterinária, que agenda a consulta via `IConsultaRepository` (correto) mas instancia `nodemailer` diretamente dentro do `executar()` para enviar o email de confirmação.
- `tipo_artefato`: `codigo`
- `fase_sdlc`: `builder`

**Auditoria executada (seguindo o prompt ao pé da letra):**

| Princípio | Score | Achado |
|---|---|---|
| Clean Architecture | 3 | Caso de uso importa e instancia `nodemailer` diretamente, infraestrutura de terceiros dentro da camada de aplicação |
| Event-Driven | 3 | Notificação deveria reagir a um evento `ConsultaAgendada`, não ser chamada síncrona dentro do caso de uso |
| SOLID | 4 | `executar()` acumula agendamento e envio de email, duas razões de mudança |

**Violações levantadas:**
- CRITICAL, Clean Architecture: import direto de `nodemailer` no caso de uso
- HIGH, Event-Driven: ausência do evento `ConsultaAgendada`
- HIGH, SOLID (SRP): mesma causa-raiz da violação acima

**Veredicto:** BLOQUEADO (existe CRITICAL).

### Problema encontrado

As três violações acima têm a **mesma causa-raiz**: o envio de email dentro do caso de uso. O prompt não diz se isso deve ser reportado uma vez (com os três princípios afetados listados) ou uma vez por princípio, como fiz aqui. Sem essa regra, o relatório infla o número de violações e o resumo executivo de "3 pontos de melhoria" pode acabar repetindo a mesma correção sob três rótulos diferentes, o que passa a falsa impressão de que o artefato tem mais problemas distintos do que realmente tem.

---

## Artefato 2 — documento (ADR curto e raso)

**Input usado:**
- `artefato`: `"# ADR-004: Banco de dados do módulo de agendamento\nStatus: Aceito\n\nVamos usar PostgreSQL porque a equipe já conhece."`
- `tipo_artefato`: `documentacao`
- `fase_sdlc`: `architecture`

**Tentativa de auditoria:**

Markdown Documentation e Governança são claramente avaliáveis (documento sem seções de Contexto, Alternativas e Consequências, decisão sem justificativa registrada). Mas ao chegar em Event-Driven e Observabilidade, não há nada no artefato para avaliar, porque a decisão é sobre escolha de banco de dados, não sobre fluxo de eventos ou instrumentação.

### Problema encontrado

O prompt exige nota de 0 a 10 para os 7 princípios sempre, sem opção de "não aplicável". Isso força uma escolha ruim: inflar a nota (mascarando que o princípio não era relevante ali) ou penalizar o artefato por um critério que nunca deveria pesar naquele tipo de entrega. O `Anti-padrão ❌` já existente na skill ("usar os mesmos critérios genéricos, sem calibrar... conforme tipo de artefato e fase") já reconhece esse problema em princípio, mas o `Prompt base` não dá o mecanismo prático para resolver.

---

## Correções propostas (aplicáveis diretamente no Prompt base)

1. **Regra de consolidação por causa-raiz:** adicionar uma instrução explícita — "Se uma mesma causa-raiz gera violação em mais de um princípio, reporte uma única entrada de violação listando todos os princípios afetados, em vez de duplicar a violação por princípio."
2. **Regra de N/A:** adicionar — "Se um princípio não é aplicável ao `tipo_artefato` ou à `fase_sdlc` informados (ex: Event-Driven ou Observabilidade para um ADR de escolha de banco de dados), marque o princípio como N/A na tabela de score em vez de atribuir nota, e não conte esse princípio na média nem no veredicto."

## Conclusão do piloto

O critério de sucesso documentado (`## Critério de sucesso`) continua correto e verificável para o caminho feliz. As duas lacunas encontradas são de precisão de execução, não de estrutura, o tipo de problema que só aparece rodando a skill contra artefato real, confirmando que vale manter esse tipo de piloto como prática recorrente antes de publicar mudanças relevantes em skills de auditoria.
