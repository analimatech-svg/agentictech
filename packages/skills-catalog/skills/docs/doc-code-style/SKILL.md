---
name: doc-code-style
description: "Gera o guia de estilo de código do time, definindo convenções de nomenclatura, formatação com exemplos corretos e incorretos, estrutura de arquivos e diretórios, padrão de commits Conventional Commits, regras de lint principais e justificativas para regras mais restritivas, a partir da stack tecnológica, das ferramentas de lint disponíveis e das preferências já decididas pelo time. Use quando o usuário estiver formalizando ou padronizando convenções de código para uma stack específica (ex: TypeScript, React, Node.js, Python, Go) e quiser um documento de referência para onboarding e revisão de código. Também aciona em 'guia de estilo de código', 'convenções de código', 'padrão de commits', 'regras de lint'. NÃO use para documentar a arquitetura técnica do sistema (isso é doc-architecture) nem para modelar entidades e schema de dados (isso é doc-data-model)."
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: 1.0.0
---

# Skill: Guia de Estilo de Código

## Quando usar

- Quando o usuário estiver formalizando ou padronizando convenções de código para uma stack específica (ex: TypeScript, React, Node.js, Python, Go) e quiser um documento de referência para onboarding e revisão de código.
- Também aciona em pedidos como "guia de estilo de código", "convenções de código", "padrão de commits" ou "regras de lint".

## Quando NÃO usar

- Para documentar a arquitetura técnica do sistema (isso é a skill doc-architecture).
- Para modelar entidades e schema de dados (isso é a skill doc-data-model).

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Architecture |
| Categoria | docs |
| Nível mínimo Maestro | Praticante |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 1.0.0 |

## Objetivo

Gerar o guia de estilo de código do time, definindo convenções de nomenclatura, formatação, estrutura de arquivos, padrão de commits (Conventional Commits), regras de lint e princípios de legibilidade que garantam consistência e manutenibilidade ao longo do projeto.

## Input

| Campo | Obrigatório | Descrição |
|---|---|---|
| stack_tecnologica | Sim | Linguagens e frameworks adotados (ex: TypeScript, React, Node.js, Python, Go) |
| ferramentas_lint | Não | Ferramentas de análise estática disponíveis (ESLint, Prettier, Black, golangci-lint, etc.) |
| preferencias_time | Não | Decisões já tomadas pelo time: aspas simples ou duplas, espaços ou tabs, tamanho de linha |
| contexto_projeto | Não | Tipo de projeto (API REST, frontend, CLI, biblioteca) para ajustar as convenções relevantes |

## Output

- **Formato:** Markdown
- **Arquivo sugerido:** `docs/code-style.md`
- **Campos obrigatórios:** convenções de nomenclatura, formatação com exemplos corretos e incorretos, estrutura de arquivos e diretórios, padrão de commits (Conventional Commits), regras de lint principais, seção de justificativas para regras restritivas

## Prompt base

```
You are a specialized AI assistant for software documentation.
Generate a code style guide based on the provided stack and team preferences.

Structure:
1. NAMING CONVENTIONS: Rules for variables, functions, classes, files, constants and interfaces.
   For each: rule description + correct example + incorrect example

2. FORMATTING: Indentation (spaces vs tabs, amount), maximum line length, quotes (single vs double), semicolons, trailing commas.
   For each: rule + correct example + incorrect example

3. FILE AND DIRECTORY STRUCTURE: How to organize files in the project. Include a representative example tree.

4. COMMIT STANDARD (Conventional Commits):
   - Types: feat, fix, docs, refactor, test, chore, perf, ci
   - Format: type(scope): short description in imperative
   - Examples: correct and incorrect
   - Breaking changes: how to flag with BREAKING CHANGE footer

5. MAIN LINT RULES: The 5 to 10 most important rules configured in the linting tool, with rationale

6. RATIONALE SECTION: For the most restrictive rules, explain why the team adopted them. Developers follow rules they understand better than rules they just obey.

Language: Brazilian Portuguese
```

## Anti-padrões

**Anti-padrão ❌:** Descrever uma regra de nomenclatura ou formatação apenas em texto, sem exemplo de código correto e incorreto lado a lado.
**Comportamento correto ✅:** Acompanhar toda regra de um exemplo correto e um incorreto, porque o desenvolvedor entende a convenção mais rápido vendo o contraste do que lendo a descrição isolada.

**Anti-padrão ❌:** Listar dezenas de regras de lint sem justificar por que cada uma foi adotada, tratando a ferramenta como autoridade absoluta e não discutível.
**Comportamento correto ✅:** Incluir a seção de justificativas para as regras mais restritivas, explicando o "por quê", já que o time segue melhor regras que entende do que regras que apenas obedece.

**Anti-padrão ❌:** Definir o padrão de commits de forma genérica ("use mensagens claras") sem especificar os tipos do Conventional Commits nem como sinalizar uma breaking change.
**Comportamento correto ✅:** Especificar os tipos (feat, fix, docs, refactor, test, chore, perf, ci), o formato `tipo(escopo): descrição` e o rodapé `BREAKING CHANGE` para mudanças que quebram compatibilidade.

## Exemplo prático

**Contexto:** O time de um painel de gestão financeira para pequenos escritórios de contabilidade quer formalizar o guia de estilo de código antes de abrir a base para novos desenvolvedores.

**Input de exemplo:**
- `stack_tecnologica`: TypeScript, React, Node.js
- `ferramentas_lint`: ESLint com plugin `@typescript-eslint`, Prettier
- `preferencias_time`: aspas simples, 2 espaços de indentação, linha máxima de 100 caracteres
- `contexto_projeto`: API REST de conciliação bancária consumida por um front-end React

**Trecho do output esperado:**
```markdown
## 1. NAMING CONVENTIONS

**Variáveis e funções:** camelCase, nome revela intenção.
- Correto: `const saldoConciliado = calcularSaldo(lancamentos)`
- Incorreto: `const s = calc(l)`

## 4. COMMIT STANDARD (Conventional Commits)

Tipos: feat, fix, docs, refactor, test, chore, perf, ci
Formato: `tipo(escopo): descrição curta no imperativo`

Correto: `feat(conciliacao): adiciona filtro por data de lançamento`
Incorreto: `mudancas no filtro`

Breaking change: adicionar rodapé `BREAKING CHANGE: o endpoint /lancamentos deixou de aceitar o parâmetro 'periodo' em favor de 'dataInicio' e 'dataFim'`

## 6. RATIONALE SECTION
A linha máxima de 100 caracteres foi adotada porque o time revisa código lado a lado em monitores widescreen, e linhas maiores que isso obrigam rolagem horizontal durante o code review.
```

## Critério de sucesso

- [ ] Cada regra de nomenclatura e formatação tem exemplo de código correto E incorreto
- [ ] O padrão de commit está especificado com tipos (fix:, feat:, docs:, refactor:, test:, chore:, perf:)
- [ ] A seção de justificativas explica o "por que" das regras mais restritivas ou menos óbvias
- [ ] A estrutura de diretórios está representada com uma árvore de exemplo comentada
- [ ] As regras de lint estão listadas com o nome da regra na ferramenta e o motivo de sua ativação

## Boas práticas verificadas

- [ ] Conventional Commits: formato está especificado com exemplos para mudanças que quebram compatibilidade (BREAKING CHANGE)
- [ ] SOLID: regras de nomenclatura incentivam nomes que revelam intenção (Clean Code, Ubiquitous Language do DDD)
- [ ] Legibilidade: o guia prioriza código que se lê como prosa, não código que demonstra esperteza
- [ ] Configuração automatizada: regras que podem ser verificadas por lint estão na ferramenta, não apenas no documento
- [ ] O guia está versionado junto ao código e é atualizado quando o time toma novas decisões de estilo
