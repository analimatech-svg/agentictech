---
name: doc-knowledge-base
description: Gera artigos estruturados para uma base de conhecimento sobre o sistema, cobrindo como ele funciona, como resolver problemas comuns, como configurar funcionalidades e como tratar erros frequentes, organizados por categoria e com tags para facilitar a busca, com título sempre em forma de dúvida ou tarefa real do usuário, nunca um conceito técnico. Use quando o usuário tiver perguntas frequentes de suporte agrupadas por tema, e opcionalmente incidentes já resolvidos ou um guia do usuário existente, e precisar transformar isso em artigos publicáveis por categoria. Também aciona em 'base de conhecimento', 'artigo de FAQ', 'documentação de suporte', 'troubleshooting para usuário final'. NÃO use para relatar um bug específico ainda não resolvido (isso é doc-bug-report) nem para documentar a arquitetura técnica interna do sistema (isso é doc-architecture).
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: 1.1.0
---

# Skill: Base de Conhecimento

## Quando usar

- Quando existem perguntas frequentes de suporte já agrupadas por tema e é preciso transformá-las em artigos publicáveis, organizados por categoria e com tags de busca.
- Quando há incidentes já resolvidos ou um guia do usuário existente que pode virar conteúdo de base de conhecimento.
- Também aciona em pedidos como "base de conhecimento", "artigo de FAQ", "documentação de suporte" ou "troubleshooting para usuário final".

## Quando NÃO usar

- Para relatar um bug específico ainda não resolvido, use a doc-bug-report.
- Para documentar a arquitetura técnica interna do sistema, use a doc-architecture.

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Monitor |
| Categoria | docs |
| Nível mínimo Maestro | Praticante |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 1.1.0 |

## Objetivo

Gerar artigos estruturados para uma base de conhecimento sobre o sistema, cobrindo como ele funciona, como resolver problemas comuns, como configurar funcionalidades e como tratar erros frequentes, organizados por categoria e com tags para facilitar a busca.

## Input

| Campo | Tipo | Obrigatório | Descrição |
|---|---|---|---|
| perguntas_suporte | lista de strings | Sim | Perguntas frequentes recebidas pelo suporte, agrupadas por tema |
| incidentes_registrados | string (Markdown) | Não | Incidentes resolvidos que geraram aprendizado reutilizável |
| guia_do_usuario | string (Markdown) | Não | Guia do usuário existente, usado como base para artigos de como usar |
| categorias | lista de strings | Sim | Estrutura de categorias da base (ex: Como usar, Configuração, Resolução de problemas) |
| tags_existentes | lista de strings | Não | Tags já em uso na base, para manter consistência na taxonomia |

## Output

- **Formato:** Markdown
- **Arquivo sugerido:** `docs/kb/{categoria}/{slug-do-artigo}.md`
- **Campos obrigatórios:** título em forma de dúvida ou tarefa, categoria, tags, introdução de uma linha, corpo do artigo com passo a passo ou explicação, seção de troubleshooting (quando aplicável), artigos relacionados

## Prompt base

```
You are a specialized AI assistant for software documentation.
Generate knowledge base articles based on the provided context.

Rules:
- Each article title must reflect a real user question or task (e.g., "Como resetar minha senha", "Por que o relatório não carrega?") — never a technical concept as the title.
- Troubleshooting articles must follow the structure: Symptom, Probable cause, Solution (numbered steps).
- Each article must be self-contained: the reader should not need to read another article to resolve their issue.
- Tag each article with 3 to 5 relevant tags from the existing taxonomy. If a new tag is needed, propose it explicitly.
- Group articles into the defined categories. Suggest a new category only if none of the existing ones fits.
- Structure per article: Title, Category, Tags, One-line summary, Body (steps or explanation), Related articles.

Context:
- Support questions: {perguntas_suporte}
- Registered incidents: {incidentes_registrados}
- User guide: {guia_do_usuario}
- Categories: {categorias}
- Existing tags: {tags_existentes}

Language: Brazilian Portuguese
```

## Anti-padrões

**Anti-padrão ❌:** Título do artigo nomeado a partir de um conceito técnico interno, como "Configuração do Módulo de Autenticação", em vez da dúvida real que o usuário digitaria na busca.
**Comportamento correto ✅:** Título formulado como pergunta ou tarefa real do usuário, como "Como resetar minha senha", extraído diretamente das perguntas de suporte fornecidas em `perguntas_suporte`.

**Anti-padrão ❌:** Artigo de troubleshooting que descreve apenas a solução, sem explicitar o sintoma percebido pelo usuário nem a causa provável, obrigando o leitor a adivinhar se aquele artigo resolve o problema dele.
**Comportamento correto ✅:** Seguir sempre a estrutura sintoma, causa provável e solução em passos numerados, para que o usuário confirme em segundos que está no artigo certo antes de executar qualquer passo.

**Anti-padrão ❌:** Artigo que remete o leitor a outro artigo da base para completar a solução (ex: "veja também o artigo sobre configuração de conta"), quebrando a autocontenção exigida.
**Comportamento correto ✅:** Cada artigo é autossuficiente, com todos os passos necessários para resolver o problema; links para artigos relacionados aparecem apenas como leitura complementar, nunca como pré-requisito.

## Exemplo prático

**Contexto:** o suporte de uma plataforma de agendamento de consultas veterinárias online recebeu volume alto de dúvidas sobre cancelamento e reagendamento de consultas, e a equipe quer transformar isso em artigos publicáveis de base de conhecimento.

**Input de exemplo:**
- `perguntas_suporte`: ["Como cancelo uma consulta agendada", "Por que não consigo reagendar minha consulta", "Como sei se o veterinário confirmou o horário"]
- `categorias`: ["Como usar", "Configuração", "Resolução de problemas"]
- `tags_existentes`: ["agendamento", "pagamento", "conta"]

**Trecho do output esperado:**
```
### Como cancelar uma consulta agendada

Categoria: Resolução de problemas
Tags: agendamento, cancelamento, consulta

Você pode cancelar uma consulta agendada até 2 horas antes do horário marcado, direto pelo aplicativo.

Sintoma: o botão de cancelar não aparece na tela da consulta.
Causa provável: a consulta está a menos de 2 horas do horário marcado, período em que o cancelamento pela tela é bloqueado automaticamente.
Solução:
1. Abra "Minhas consultas" e toque na consulta desejada.
2. Toque em "Cancelar consulta".
3. Se o botão não aparecer, contate o suporte pelo chat informando o código da consulta.

Artigos relacionados: Como reagendar uma consulta, Política de cancelamento e reembolso
```

## Critério de sucesso

- [ ] Cada artigo tem título que corresponde a uma dúvida ou tarefa real do usuário, não a um conceito técnico
- [ ] Artigos de resolução de problemas seguem a estrutura sintoma, causa provável e solução passo a passo
- [ ] A base tem estrutura de categorias navegável e cada artigo está classificado corretamente
- [ ] Cada artigo é autocontido: o usuário resolve o problema sem precisar consultar outro artigo
- [ ] Tags estão presentes em todos os artigos e seguem a taxonomia definida

## Boas práticas verificadas

- [ ] Títulos orientados à tarefa ou dúvida real (não ao componente técnico)
- [ ] Artigos de troubleshooting com os três campos: sintoma, causa provável, solução numerada
- [ ] Artigos relacionados listados ao final para facilitar navegação contextual
- [ ] Taxonomia de tags consistente, sem duplicatas ou variações de grafia
- [ ] Base organizada em categorias claras, com quantidade equilibrada de artigos por categoria
