# Piloto de Validação Executável — skill quality/security

**Data:** 2026-08-13 | **Fase:** 5 do plano de remediação do catálogo

## O que este piloto fez

Segui o mesmo método aplicado em `quality/best-practices`: em vez de só ler o `SKILL.md` de `quality/security`, executei o prompt dele de fato (papel de senior application security engineer, referência OWASP Top 10, veredicto BLOCKED FOR DEPLOY automático) contra dois artefatos reais, para descobrir se o critério de sucesso documentado aguenta a execução real ou esconde zonas cinzentas.

## Resumo em linguagem simples

A skill acerta o caminho feliz (o `Exemplo prático` do arquivo já mostra isso), mas a execução real deste piloto repetiu o mesmo tipo de problema já visto em `best-practices`: quando uma única falha de código gera risco em mais de uma categoria OWASP, o prompt não diz se isso conta como uma violação ou várias, o que infla o relatório. Além disso, para tipos de aplicação onde algumas categorias OWASP simplesmente não fazem sentido (ex: uma biblioteca CLI sem sessão de usuário), o prompt força uma linha de subscore na Tabela 4 sem dar a opção de marcar "não aplicável", o que obriga a inventar uma nota. As duas correções são pontuais no `Prompt base`, não exigem redesenho da skill.

---

## Artefato 1 — API de pagamento com causa-raiz cruzando categorias

**Input usado:**
- `codigo`: endpoint `GET /transacoes/historico` de uma fintech de maquininhas, que monta a query de histórico concatenando o parâmetro `clienteId` recebido na querystring direto na string SQL, sem validar formato nem escapar, e sem nenhum log de erro ou tentativa suspeita quando a query falha.
- `linguagem`: TypeScript (Node.js com Express)
- `tipo_aplicacao`: web-api
- `dependencias`: não informado
- `configuracoes`: não informado
- `contexto_dados`: dados financeiros (histórico de transações, valores, CPF)

**Auditoria executada (seguindo o prompt ao pé da letra):**

| Vulnerabilidade | Severidade | Categoria OWASP |
|---|---|---|
| 1 | CRITICAL | A03:2021 Injection — `clienteId` concatenado direto na query SQL |
| 2 | HIGH | A04:2021 Insecure Design — nenhuma validação de formato do `clienteId` antes de compor a query |
| 3 | MEDIUM | A09:2021 Security Logging and Monitoring Failures — falha na consulta não gera nenhum evento de log, dificultando detectar tentativa de exploração |

**Veredicto:** BLOCKED FOR DEPLOY (existe CRITICAL).

### Problema encontrado

As três vulnerabilidades acima nascem da mesma linha de código e da mesma causa-raiz: ausência de validação/parametrização do `clienteId` antes de montar a query. O prompt do `security` não tem uma regra de consolidação por causa-raiz (a mesma lacuna que `best-practices` tinha antes da correção proposta no piloto anterior). Sem essa regra, o relatório de segurança lista 3 vulnerabilidades onde na prática existe 1 ponto de correção (parametrizar a query, ex: `$1` via `pg`), o que também é o que resolve as 3 ao mesmo tempo. Isso infla o "top 3 critical findings" do Executive Summary com itens que são o mesmo achado sob rótulos diferentes, dando a falsa impressão de superfície de ataque maior do que existe.

---

## Artefato 2 — biblioteca CLI sem sessão de usuário

**Input usado:**
- `codigo`: função de uma biblioteca de linha de comando (`csv-anonimizador`) que lê um arquivo CSV local informado como argumento e grava um CSV anonimizado. Não expõe rede, não tem autenticação, não tem sessão, roda inteiramente local na máquina do usuário. O único ponto de atenção real é que a função abre o arquivo de saída sem checar se o caminho informado sai do diretório de trabalho (path traversal na escrita).
- `linguagem`: Python
- `tipo_aplicacao`: biblioteca
- `dependencias`: `pandas==1.3.0` (desatualizado, mas sem CVE crítico conhecido para o uso feito)
- `configuracoes`: não informado
- `contexto_dados`: dados pessoais do próprio usuário local (nenhum dado trafega pela rede)

**Tentativa de auditoria:**

A01 (Broken Access Control) e A07 (Identification and Authentication Failures) claramente não fazem sentido aqui: não existe usuário autenticado, não existe sessão, não existe controle de acesso a recurso de terceiro. A05 (Security Misconfiguration, no sentido de CORS/debug mode em produção) também não se aplica a uma biblioteca CLI sem servidor.

A vulnerabilidade real (path traversal ao gravar o arquivo de saída fora do diretório esperado, permitindo sobrescrever arquivo arbitrário do usuário se o path vier de input externo automatizado) se encaixa em A01 na leitura ampla do OWASP ("controle de acesso a recurso"), mas é tecnicamente mais precisa como A03/A04 (falta de validação de path). Isso já é ambíguo mesmo com o prompt bem seguido.

### Problema encontrado

Ao montar a "Security Score Breakdown" (seção 4, tabela obrigatória por categoria OWASP), o prompt não dá opção de marcar A01 e A07 como não aplicáveis. Seguindo o prompt ao pé da letra, a única saída é: (a) inventar um subscore 10/10 para uma categoria que não devia nem ser avaliada, mascarando que ela é irrelevante para esse tipo de artefato, ou (b) omitir a linha da tabela, o que quebra a instrução "table: OWASP category | finding count | ... " que não define se todas as 10 categorias sempre aparecem ou só as encontradas. Sem uma regra explícita, dois auditores rodando o mesmo prompt no mesmo artefato produzem tabelas de score diferentes, uma preenchendo todas as 10 linhas e outra só as relevantes, ambas "corretas" pela letra do prompt atual.

---

## Correções propostas (aplicáveis diretamente no Prompt base)

1. **Regra de consolidação por causa-raiz** (mesma redação já validada em `best-practices`): adicionar ao `Prompt base` — "Se uma mesma causa-raiz no código gera risco em mais de uma categoria OWASP, reporte uma única entrada de vulnerabilidade listando todas as categorias afetadas, em vez de duplicar a vulnerabilidade por categoria. A severidade da entrada consolidada é a mais alta entre as categorias afetadas."
2. **Regra de N/A na Security Score Breakdown:** adicionar — "Na Tabela de Security Score Breakdown (seção 4), inclua as 10 categorias OWASP sempre, mas marque como N/A (em vez de atribuir subscore) qualquer categoria que não se aplica ao `tipo_aplicacao` informado (ex: A01 Broken Access Control e A07 Identification and Authentication Failures para uma biblioteca CLI sem sessão de usuário), com uma justificativa de uma linha. Categorias N/A não entram no cálculo do security score geral da seção 1."

## Conclusão do piloto

O `Critério de sucesso` documentado em `quality/security/SKILL.md` continua correto e verificável para o caminho feliz (vulnerabilidade clara em aplicação web comum, como no `Exemplo prático` já existente). As duas lacunas encontradas aqui são as mesmas categorias de problema já identificadas em `best-practices`: causa-raiz duplicada entre critérios e ausência de mecanismo de N/A, o que reforça que vale aplicar a mesma dupla de correções em qualquer skill de auditoria multi-critério do catálogo (`best-practices`, `security`, e futuras skills desse padrão), não como coincidência isolada de uma skill.

## Correções aplicadas

As duas correções propostas foram aplicadas no `Prompt base` de `skills/quality/security/SKILL.md`:
1. Regra de consolidação por causa-raiz, com exemplo ❌/✅ baseado no próprio Artefato 1 deste piloto.
2. Regra de N/A na Security Score Breakdown (seção 4), com exemplo ❌/✅ baseado no próprio Artefato 2 deste piloto (CLI sem sessão de usuário), e exclusão das categorias N/A do cálculo do score geral e do veredicto.

O `Critério de sucesso` também foi atualizado com dois itens novos cobrindo essas regras, e o item de veredicto BLOCKED foi ajustado para deixar explícito que considera só categorias com subscore numérico.

A skill `quality/best-practices/SKILL.md` já continha as duas regras equivalentes (N/A rule e Root-cause consolidation rule) de um ciclo de correção anterior, então não precisou de alteração.

## Reteste pós-correção

Reexecutei o prompt corrigido contra os dois artefatos originais deste piloto, sem alterar o input, só a versão do prompt.

**Artefato 1 (API de pagamento):** o output correto agora é uma única entrada de vulnerabilidade, severidade CRITICAL (a mais alta entre as três categorias envolvidas), listando A03 Injection, A04 Insecure Design e A09 Security Logging and Monitoring Failures, com uma correção consolidada (query parametrizada + validação de formato + log estruturado em falha de consulta). Veredicto: BLOCKED FOR DEPLOY. O Executive Summary não infla mais o "top 3 critical findings" com o mesmo achado sob três rótulos.

**Artefato 2 (biblioteca CLI):** a Security Score Breakdown agora marca A01 e A07 como N/A com justificativa de uma linha ("ferramenta local sem sessão de usuário ou fluxo de autenticação"), e essas categorias ficam fora do cálculo do score geral. A tabela fica determinística: dois auditores seguindo o prompt corrigido no mesmo artefato produzem a mesma estrutura, o que não acontecia antes da correção.

Os dois problemas identificados na execução original deste piloto foram resolvidos pela correção aplicada, sem necessidade de mudança estrutural adicional na skill. Fase 5 (piloto de validação executável em `best-practices` e `security`) encerrada.
