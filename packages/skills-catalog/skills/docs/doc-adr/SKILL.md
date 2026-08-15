---
name: doc-adr
description: "Registra uma decisão de arquitetura relevante no padrão Michael Nygard, documentando o contexto que gerou a necessidade de decidir, pelo menos duas alternativas consideradas com prós e contras, a decisão tomada, o motivo da escolha e as consequências positivas e negativas esperadas. Use quando o usuário precisar formalizar uma escolha de arquitetura já tomada (ex: banco de dados, framework, padrão de integração, estratégia de autenticação) em um documento numerado ADR-NNN, opcionalmente referenciando ADRs anteriores relacionados. Também aciona em 'registrar decisão de arquitetura', 'ADR', 'Architecture Decision Record', 'por que escolhemos X'. NÃO use para descrever a arquitetura completa do sistema (isso é doc-architecture) nem para especificar contratos de API (isso é doc-api-contract)."
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: 1.0.0
---

# Skill: ADR (Architecture Decision Record)

## Quando usar

- Quando o usuário precisar formalizar uma escolha de arquitetura já tomada (ex: banco de dados, framework, padrão de integração, estratégia de autenticação) em um documento numerado ADR-NNN, opcionalmente referenciando ADRs anteriores relacionados.
- Também aciona em pedidos como "registrar decisão de arquitetura", "ADR", "Architecture Decision Record" ou "por que escolhemos X".

## Quando NÃO usar

- Para descrever a arquitetura completa do sistema (isso é a skill doc-architecture).
- Para especificar contratos de API (isso é a skill doc-api-contract).

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Architecture |
| Categoria | docs |
| Nível mínimo Maestro | Praticante |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 1.0.0 |

## Objetivo

Registrar uma decisão de arquitetura relevante no padrão Michael Nygard, documentando o contexto que gerou a decisão, as alternativas consideradas com prós e contras, a decisão tomada, o motivo da escolha e as consequências esperadas.

## Input

| Campo | Obrigatório | Descrição |
|---|---|---|
| decisao | Sim | Descrição da decisão de arquitetura a ser registrada |
| contexto | Sim | Situação, problema ou necessidade que originou a necessidade de decidir |
| alternativas | Sim | Pelo menos duas opções consideradas antes da decisão final |
| restricoes | Não | Restrições técnicas, de negócio, de prazo ou de equipe que influenciaram a escolha |
| numero_sequencial | Sim | Número do ADR no formato ADR-NNN (ex: ADR-001, ADR-002) |
| adrs_relacionados | Não | Números de ADRs anteriores que influenciam ou são influenciados por este |

## Output

- **Formato:** Markdown
- **Arquivo sugerido:** `docs/adr/ADR-NNN-titulo-da-decisao.md`
- **Campos obrigatórios:** número, título, data, status, contexto, alternativas com prós e contras, decisão, motivo, consequências positivas e negativas

## Prompt base

```
You are a specialized AI assistant for software documentation.
Generate an Architecture Decision Record (ADR) following the Michael Nygard format.

Structure:
# ADR-NNN: [Decision Title]

**Date:** YYYY-MM-DD
**Status:** Proposed | Accepted | Deprecated | Amended | Superseded by ADR-NNN

## Context
[The situation that forced this decision. Include technical, business or team constraints.]

## Alternatives Considered
### Option 1: [Name]
- Pros: ...
- Cons: ...

### Option 2: [Name]
- Pros: ...
- Cons: ...

### Option N: [Name] (if applicable)
- Pros: ...
- Cons: ...

SINGLE-ALTERNATIVE EXCEPTION: only fabricate a second option if none genuinely exists. If, after honest analysis, only one alternative is actually viable because of a pre-existing hard constraint that is out of scope for this decision (e.g., a signed vendor contract, a regulatory requirement, a platform already mandated by a prior ADR), do not invent a straw-man second option just to satisfy the "at least two alternatives" expectation. Instead, replace the "### Option 1 / Option 2" structure with a single subsection:
### Why no real alternative exists
[Name the hard constraint, where it comes from, and why it eliminates every other option before comparison could even happen.]
- ❌ Inventing "Option 2: MongoDB" with a generic "Cons: less relational support" when the only real reason MongoDB was never on the table is that the client's enterprise contract restricts hosting to a single approved AWS RDS instance.
- ✅ "### Why no real alternative exists — The client's enterprise contract with AWS (signed before this project started, contract #4471) restricts all data hosting to RDS instances within their existing account. Any non-RDS option would require contract renegotiation, which is outside the scope of this technical decision."

## Decision
[The chosen option, stated clearly in one sentence.]

## Rationale
[Why this option was chosen over the others. Reference the constraints that made this option the best fit.]

## Consequences
**Positive:**
- ...

**Negative:**
- ...
- [Include at least one negative consequence — no decision is free of trade-offs]

**Related ADRs:** [List if applicable]

## Amendment Log (include only if Status is Amended)
[Table: Date | What was corrected | Why | Author. Use this section instead of "Superseded by ADR-NNN" whenever the DECISION itself has not changed — only the text describing it needs correction (e.g., a wrong citation, an outdated pros/cons detail, a broken link, a factual error in the context). "Superseded by ADR-NNN" stays reserved for cases where the decision itself is being replaced by a different decision. Amending an ADR does not change its Decision or Consequences sections retroactively — it only logs the correction; the original Decision text stands.]
- ❌ Creating ADR-022 "Supersedes ADR-014" just to fix a wrong reference to "ADR-009" that should have said "ADR-011" in the Context section — the decision to use RabbitMQ never changed.
- ✅ Setting ADR-014's Status to "Amended" and adding an Amendment Log entry: "2026-08-13 | Corrected reference from ADR-009 to ADR-011 in Context section | Original citation pointed to the wrong ADR number | [author]" — the Decision and Consequences remain exactly as originally accepted.

Language: Brazilian Portuguese
```

## Anti-padrões

**Anti-padrão ❌:** Registrar o ADR com apenas uma opção descrita, apresentando a decisão já tomada como se fosse a única alternativa possível.
**Comportamento correto ✅:** Documentar pelo menos duas alternativas reais com prós e contras específicos, mesmo quando a decisão final já estava clara antes de escrever o documento.

**Anti-padrão ❌:** Listar apenas consequências positivas da decisão, omitindo qualquer trade-off ou custo assumido.
**Comportamento correto ✅:** Incluir sempre pelo menos uma consequência negativa concreta, porque nenhuma decisão de arquitetura é livre de trade-offs.

**Anti-padrão ❌:** Editar um ADR já aceito para refletir um novo entendimento, sobrescrevendo o registro histórico da decisão original.
**Comportamento correto ✅:** Tratar o ADR aceito como imutável e criar um novo ADR que referencia e supera o anterior (`Superseded by ADR-NNN`) quando a decisão em si muda.

**Anti-padrão ❌:** Criar um novo ADR "Supersedes ADR-NNN" só para corrigir uma citação errada, um link quebrado ou um detalhe factual do texto, quando a decisão documentada continua exatamente a mesma.
**Comportamento correto ✅:** Usar o status `Amended` e registrar a correção na seção `Amendment Log`, mantendo a Decisão e as Consequências originais intactas. `Superseded by ADR-NNN` é reservado para quando a decisão em si é substituída, não para correção de texto.

**Anti-padrão ❌:** Inventar uma segunda alternativa genérica só para cumprir a exigência de "pelo menos duas opções", quando na prática só existe uma opção viável por causa de uma restrição pré-existente fora do escopo da decisão.
**Comportamento correto ✅:** Quando só existe uma alternativa genuína, documentar isso explicitamente na subseção "Why no real alternative exists", nomeando a restrição concreta, em vez de fabricar um segundo "Option" artificial.

## Exemplo prático

**Contexto:** Um sistema de agendamento de consultoria precisa decidir como enviar lembretes de sessão aos consultores e clientes um dia antes do horário marcado.

**Input de exemplo:**
- `decisao`: adotar fila de mensageria assíncrona para disparo de lembretes de sessão
- `contexto`: os lembretes hoje são enviados por um job síncrono que roda dentro da requisição de criação da sessão, o que já causou dois timeouts em produção quando o provedor de e-mail estava lento
- `alternativas`: 1) manter o envio síncrono e apenas aumentar o timeout, 2) mover o envio para uma fila (RabbitMQ) processada por um worker separado, 3) delegar o envio a um serviço terceirizado de notificação transacional
- `numero_sequencial`: ADR-014
- `adrs_relacionados`: ADR-009 (escolha do RabbitMQ como broker padrão)

**Trecho do output esperado:**
```markdown
# ADR-014: Uso de fila assíncrona para lembretes de sessão

**Date:** 2026-08-13
**Status:** Accepted

## Context
O envio de lembretes ocorre hoje de forma síncrona dentro da requisição de criação da sessão, o que já causou dois timeouts em produção quando o provedor de e-mail respondeu lentamente.

## Alternatives Considered
### Option 1: Manter envio síncrono, aumentar timeout
- Pros: nenhuma mudança de infraestrutura
- Cons: não resolve a causa raiz, apenas adia a falha

### Option 2: Fila assíncrona (RabbitMQ)
- Pros: desacopla a criação da sessão do envio do lembrete; reaproveita o broker já adotado na ADR-009
- Cons: exige um worker novo para consumir a fila

## Decision
Adotar fila assíncrona via RabbitMQ para o envio de lembretes de sessão.

## Consequences
**Positive:**
- Elimina o timeout na criação da sessão

**Negative:**
- Lembretes podem atrasar alguns segundos em caso de fila congestionada
```

## Critério de sucesso

- [ ] Pelo menos duas alternativas estão descritas com prós e contras de cada uma, OU, quando só existe uma alternativa genuína por restrição pré-existente documentada, a subseção "Why no real alternative exists" está presente em vez de uma segunda opção fabricada
- [ ] A decisão tem consequências positivas E negativas documentadas (toda decisão tem trade-offs)
- [ ] O ADR está numerado sequencialmente e vinculado ao contexto do projeto
- [ ] O status está definido (Proposto, Aceito, Obsoleto, Emendado ou Substituído por ADR-NNN)
- [ ] Se o status é Emendado, a seção Amendment Log registra o que foi corrigido e por quê, sem alterar a Decisão ou as Consequências originais; correções de texto usam Emendado, não um novo ADR "Substitui"
- [ ] O motivo da escolha é específico e referencia as restrições que tornaram essa opção a melhor

## Boas práticas verificadas

- [ ] O contexto descreve o problema de negócio ou técnico, não a solução
- [ ] Prós e contras são concretos e mensuráveis, não opiniões genéricas
- [ ] ADRs anteriores relacionados estão referenciados explicitamente
- [ ] A Decisão e as Consequências são imutáveis após aceito: mudança de entendimento sobre a decisão em si gera um novo ADR (`Superseded by ADR-NNN`), nunca edita o existente; apenas correções de texto que não alteram a decisão usam o status `Amended` com registro no Amendment Log
- [ ] O título é uma frase nominal que resume a decisão (ex: "Uso de PostgreSQL como banco principal")
