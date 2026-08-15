---
name: doc-changelog
description: Gera o changelog de uma release seguindo o padrão Keep a Changelog, com linguagem acessível a não técnicos e versionamento SemVer, a partir de uma lista de commits no formato Conventional Commits, da versão anterior, da versão atual e da data de publicação. Use quando o usuário estiver preparando uma release e precisar transformar commits técnicos (feat, fix, chore, refactor) nas seções Added, Changed, Deprecated, Removed, Fixed e Security, com link de comparação de versões quando aplicável. Também aciona em 'gerar changelog', 'notas da release', 'Keep a Changelog', 'CHANGELOG.md'. NÃO use para escrever notas de release voltadas ao usuário final com tom de marketing (isso é a skill doc-release-notes) nem para planejar a sequência de passos do deploy em si (isso é doc-deploy-plan).
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: 1.1.0
---

# Skill: Changelog de Release

## Quando usar

- Quando o usuário estiver preparando uma release e precisar transformar commits técnicos (feat, fix, chore, refactor) nas seções Added, Changed, Deprecated, Removed, Fixed e Security, com link de comparação de versões quando aplicável.
- Também aciona em pedidos como "gerar changelog", "notas da release", "Keep a Changelog" ou "CHANGELOG.md".

## Quando NÃO usar

- Para escrever notas de release voltadas ao usuário final com tom de marketing (isso é a skill doc-release-notes).
- Para planejar a sequência de passos do deploy em si (isso é a skill doc-deploy-plan).

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Builder / Deploy |
| Categoria | docs |
| Nível mínimo Maestro | Aprendiz |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 1.1.0 |

## Objetivo

Gerar o changelog de uma release seguindo o padrão Keep a Changelog, com linguagem acessível a não-técnicos e versionamento SemVer.

## Input

| Campo | Tipo | Obrigatório | Descrição |
|---|---|---|---|
| lista_commits | lista de strings | Sim | Lista de commits no formato Conventional Commits (feat, fix, chore, refactor, etc.) |
| versao_anterior | string | Sim | Versão que estava em produção antes desta release (ex: 1.4.2) |
| versao_atual | string | Sim | Versão que será publicada nesta release (ex: 1.5.0) |
| data_release | string | Sim | Data de publicação no formato YYYY-MM-DD |
| nome_produto | string | Não | Nome do produto ou sistema, para contextualizar o documento |

## Output

- **Formato:** Markdown
- **Arquivo sugerido:** `docs/CHANGELOG.md`
- **Campos obrigatórios:** cabeçalho com versão e data, seções preenchidas (Added, Changed, Deprecated, Removed, Fixed, Security), rodapé com link para comparação de versões quando aplicável

## Prompt base

```
You are a specialized AI assistant for software documentation.
Generate a changelog entry based on the provided commit list.

Rules:
- Follow the Keep a Changelog format (keepachangelog.com)
- Organize entries by section: Added, Changed, Deprecated, Removed, Fixed, Security
- Omit empty sections entirely
- Rewrite each commit message in plain language, readable by non-technical stakeholders
- Remove commit hashes, branch names, and internal jargon
- Version must follow SemVer (MAJOR.MINOR.PATCH)
- Each entry starts with a verb in the past tense (ex: Adicionado, Corrigido, Removido)

Language: Brazilian Portuguese
```

## Anti-padrões

**Anti-padrão ❌:** Copiar a mensagem literal do commit técnico ("fix: null pointer em auth.service.ts linha 42") direto para o changelog, sem reescrever em linguagem acessível.
**Comportamento correto ✅:** Reescrever cada entrada em linguagem simples, do ponto de vista de quem usa o produto, removendo hash de commit, nome de branch e jargão interno.

**Anti-padrão ❌:** Manter todas as seções do padrão Keep a Changelog visíveis mesmo quando não há nenhuma entrada, exibindo "Deprecated: nenhuma mudança" ou similar.
**Comportamento correto ✅:** Omitir por completo qualquer seção que não tenha entradas nesta release, mostrando apenas as seções realmente preenchidas.

**Anti-padrão ❌:** Registrar uma correção que também tem implicação de segurança apenas na seção Fixed, sem destacá-la na seção Security.
**Comportamento correto ✅:** Duplicar ou realocar mudanças com impacto em segurança para a seção Security, mesmo quando também representam uma correção de bug.

## Exemplo prático

**Contexto:** Um CRM voltado para imobiliárias está fechando a release 2.3.0, que inclui exportação de leads em CSV e uma correção de falha de autorização.

**Input de exemplo:**
- `lista_commits`: ["feat(leads): adiciona exportação de leads em CSV", "fix(auth): corrige vazamento de leads de outra imobiliária via endpoint de busca", "chore(deps): atualiza dependência de geração de PDF", "refactor(dashboard): reorganiza componentes do painel de metas"]
- `versao_anterior`: 2.2.4
- `versao_atual`: 2.3.0
- `data_release`: 2026-08-13
- `nome_produto`: ImobCRM

**Trecho do output esperado:**
```markdown
## [2.3.0] - 2026-08-13

### Added
- Adicionada exportação de leads em formato CSV direto da lista de leads.

### Fixed
- Corrigido erro que fazia o painel de metas exibir dados desatualizados após reorganização do layout.

### Security
- Corrigida falha que permitia que uma imobiliária visualizasse leads pertencentes a outra imobiliária ao usar o endpoint de busca.

[2.3.0]: https://github.com/imobcrm/imobcrm/compare/v2.2.4...v2.3.0
```

## Critério de sucesso

- [ ] Cada entrada é compreensível por alguém sem conhecimento técnico do sistema
- [ ] Seções vazias estão omitidas (não aparecem com "nenhuma mudança")
- [ ] A versão segue o padrão SemVer (MAJOR.MINOR.PATCH) sem sufixos informais
- [ ] A data de release está no formato ISO 8601 (YYYY-MM-DD)
- [ ] Nenhum hash de commit, nome de branch ou referência de ticket aparece nas entradas

## Boas práticas verificadas

- [ ] Entradas escritas do ponto de vista do usuário, não do desenvolvedor
- [ ] Mudanças com impacto em segurança aparecem na seção Security, mesmo que também sejam correções
- [ ] Versões mais recentes aparecem no topo do arquivo
- [ ] Há um link para comparação entre a versão anterior e a atual (quando o repositório é acessível)
