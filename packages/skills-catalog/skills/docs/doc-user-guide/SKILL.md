---
name: doc-user-guide
description: Gera um guia do usuário que explica passo a passo como usar o sistema, com descrições visuais de cada funcionalidade, exemplos de uso real, glossário de termos técnicos e uma seção de perguntas frequentes com no mínimo cinco itens, escrito para o usuário final e não para o time técnico. Use quando existirem funcionalidades já entregues, as User Stories correspondentes e o perfil (persona) do usuário final com seu nível técnico e contexto de uso, e for necessário produzir material de suporte ao usuário depois que o sistema já está em produção. Também aciona em 'guia do usuário', 'manual de uso', 'como usar o sistema', 'documentação para usuário final'. NÃO use para mapear a experiência e os pontos de atrito do usuário ao longo de uma tarefa (isso é doc-user-journey) nem para escrever a funcionalidade do ponto de vista do backlog (isso é doc-user-story).
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: "1.1.0"
---

# Skill: Guia do Usuário

## Quando usar

- Quando existirem funcionalidades já entregues, as User Stories correspondentes e o perfil (persona) do usuário final com nível técnico e contexto de uso, e for preciso produzir material de suporte depois que o sistema já está em produção.
- Quando o pedido mencionar guia do usuário, manual de uso, "como usar o sistema" ou documentação para usuário final.

## Quando NÃO usar

- Para mapear a experiência e os pontos de atrito do usuário ao longo de uma tarefa (use doc-user-journey).
- Para escrever a funcionalidade do ponto de vista do backlog (use doc-user-story).

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Monitor |
| Categoria | docs |
| Nível mínimo Maestro | Aprendiz |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 1.1.0 |

## Objetivo

Gerar um guia do usuário que explica como usar o sistema passo a passo, com descrições visuais de cada funcionalidade, exemplos de uso real e respostas para as dúvidas mais comuns, escrito para o usuário final e não para o time técnico.

## Input

| Campo | Tipo | Obrigatório | Descrição |
|---|---|---|---|
| funcionalidades | lista de strings | Sim | Lista de funcionalidades do sistema a documentar, com descrição de cada uma |
| user_stories | string (Markdown) | Sim | User Stories entregues na versão, usadas como base para os exemplos |
| perfil_usuario | string | Sim | Perfil (persona) do usuário final: nível técnico, contexto de uso, objetivos |
| capturas_tela | lista de strings | Não | Descrições textuais ou referências de telas para compor descrições visuais |
| duvidas_frequentes | lista de strings | Não | Perguntas reais levantadas em suporte, testes de usabilidade ou entrevistas |

## Output

- **Formato:** Markdown
- **Arquivo sugerido:** `docs/guia-do-usuario-v{versao}.md`
- **Campos obrigatórios:** introdução com propósito do guia, índice de funcionalidades, passo a passo por funcionalidade, exemplo de uso real para cada funcionalidade, glossário de termos técnicos, seção de perguntas frequentes com no mínimo cinco itens

## Prompt base

```
You are a specialized AI assistant for software documentation.
Generate a user guide based on the provided context.

Rules:
- Write for the end user described in the user profile. Match their technical level — if they are non-technical, avoid all jargon.
- Every technical term must be explained in plain language at its first occurrence. Add a glossary at the end.
- Each feature section must include a real usage example (not hypothetical): describe who does what, in which context, and what the result looks like.
- Descriptions of screens and interactions must be textual but visual: describe what the user sees, where to click or type, and what happens next.
- The FAQ section must contain at least five real questions (sourced from support, user testing, or interviews when available). MINIMUM-QUESTIONS EXCEPTION: prioritize real questions sourced from {duvidas_frequentes} (support, user testing, interviews) when provided. If {duvidas_frequentes} is empty or has fewer than five entries because the feature is too new to have generated real user questions yet, you may complete the list with plausible anticipated questions grounded in the feature's actual behavior described in {funcionalidades} — but label each anticipated question explicitly (e.g., "Pergunta antecipada, ainda sem registro real de usuário") so the reader can distinguish validated from anticipated questions. Do not present an invented question as if it came from real user feedback.
- Structure: Introduction, Table of contents, Feature sections (each with steps + example), Glossary, FAQ.

Context:
- Features: {funcionalidades}
- User Stories delivered: {user_stories}
- User profile: {perfil_usuario}
- Screen descriptions: {capturas_tela}
- Frequently asked questions: {duvidas_frequentes}

Language: Brazilian Portuguese

ANTI-PATTERNS — apply blocking rules:
- BLOCKED if: any feature section describes only what the feature does without a concrete usage example showing a real person in a real context
  ❌ "A funcionalidade de exportação permite baixar dados em formato CSV."
  ✅ "Exemplo de uso: Maria, analista financeira, precisa enviar o relatório de vendas de junho para o contador. Ela acessa o módulo Relatórios, seleciona o período de 01/06 a 30/06, clica em 'Exportar' e escolhe 'CSV'. O arquivo é baixado automaticamente na pasta Downloads com o nome 'relatorio-vendas-2026-06.csv'."
- BLOCKED if: steps are written in passive voice or from the system's perspective instead of the user's perspective
  ❌ "O sistema exibe um formulário de cadastro. Os campos são preenchidos e o botão de confirmar é acionado."
  ✅ "1. Na tela inicial, clique em 'Criar conta'. 2. Preencha seu nome, e-mail e uma senha com no mínimo 8 caracteres. 3. Clique em 'Confirmar'. Você receberá um e-mail de verificação em até 2 minutos."
- BLOCKED if: a technical term appears in the body without an explanation at first occurrence and without a glossary entry
  ❌ "Clique em 'Autenticar via OAuth' para conectar sua conta."
  ✅ "Clique em 'Autenticar via OAuth' (OAuth é um padrão de segurança que permite conectar contas sem compartilhar sua senha) para conectar sua conta. Veja também: Glossário — OAuth."
```

## Anti-padrões

**Anti-padrão ❌:** Descrever a funcionalidade apenas em termos do que ela faz tecnicamente ("permite exportar dados em CSV"), sem mostrar uma pessoa real usando a funcionalidade em um contexto concreto.
**Comportamento correto ✅:** Incluir para cada funcionalidade um exemplo de uso real, com uma pessoa nomeada, o contexto que a leva a usar aquela funcionalidade e o resultado que ela obtém.

**Anti-padrão ❌:** Escrever o passo a passo na voz passiva ou do ponto de vista do sistema ("o formulário é preenchido"), obrigando o usuário a decifrar quem faz o quê.
**Comportamento correto ✅:** Escrever cada passo na perspectiva do usuário, com verbo de ação direcionado a ele, por exemplo "clique em Criar conta" e "preencha seu nome e e-mail".

**Anti-padrão ❌:** Usar um termo técnico como OAuth ou JWT sem explicação no corpo do texto, assumindo que o usuário final já conhece o jargão.
**Comportamento correto ✅:** Explicar todo termo técnico em linguagem simples na primeira ocorrência e reforçar a definição no glossário ao final do guia.

**Anti-padrão ❌:** Inventar perguntas frequentes e apresentá-las como se tivessem vindo de suporte, testes de usabilidade ou entrevistas reais, quando duvidas_frequentes está vazio porque a funcionalidade acabou de ser lançada.
**Comportamento correto ✅:** Quando não houver perguntas reais suficientes, completar o mínimo com perguntas antecipadas plausíveis, mas rotuladas explicitamente como antecipadas, nunca disfarçadas de pergunta real de usuário.

## Exemplo prático

**Contexto:** Um aplicativo de controle de estoque para pequenos restaurantes acabou de lançar o alerta de validade de insumos, e o dono do restaurante, usuário não técnico, precisa do guia de uso.

**Input de exemplo:**
- `funcionalidades`: Alerta de validade de insumos, Cadastro de fornecedores
- `user_stories`: US-031: Como Joana, dona de restaurante, quero receber um alerta quando um insumo estiver perto do vencimento, para não desperdiçar ingredientes
- `perfil_usuario`: Joana, 52 anos, dona de um restaurante familiar, usa o celular para quase tudo, não tem familiaridade com termos técnicos
- `duvidas_frequentes`: Por que o alerta não apareceu no insumo que venceu ontem?

**Trecho do output esperado:**

## Alerta de validade de insumos

Exemplo de uso: Joana cadastrou 5 kg de queijo mussarela com validade para 20/08. No dia 17/08, três dias antes do vencimento, o aplicativo envia uma notificação no celular dela: "Queijo mussarela vence em 3 dias. Restam 2 kg em estoque." Joana decide usar o queijo em um prato do dia para não perder o insumo.

Passo a passo:
1. Na tela inicial, toque em "Estoque".
2. Ao cadastrar um insumo, preencha o campo "Validade" com a data impressa na embalagem.
3. O aplicativo avisa automaticamente 3 dias antes do vencimento. Não é preciso configurar nada.

## Perguntas frequentes

**Por que o alerta não apareceu no insumo que venceu ontem?**
O alerta só é enviado se a data de validade foi cadastrada corretamente no momento da compra. Confira em "Estoque" se a data está preenchida para esse insumo.

## Critério de sucesso

- [ ] Cada funcionalidade tem um exemplo de uso real, não hipotético
- [ ] Todos os termos técnicos são explicados na primeira ocorrência do documento
- [ ] A seção de perguntas frequentes contém no mínimo cinco perguntas, sendo as reais (vindas de duvidas_frequentes) claramente distinguidas de qualquer pergunta antecipada usada para completar o mínimo quando a funcionalidade ainda não gerou perguntas reais suficientes
- [ ] O guia pode ser lido e aplicado por um usuário do perfil descrito sem consultar suporte
- [ ] O índice de funcionalidades está presente e navegável

## Boas práticas verificadas

- [ ] Linguagem compatível com o nível técnico do perfil de usuário definido
- [ ] Passo a passo numerado para cada funcionalidade, com o que o usuário vê em cada etapa
- [ ] Exemplos baseados em situações reais de uso, não em cenários genéricos
- [ ] Glossário ao final com termos relevantes e definições em linguagem simples
- [ ] Perguntas da seção FAQ extraídas de fontes reais (suporte, testes, entrevistas) quando disponíveis; perguntas antecipadas usadas para completar o mínimo estão claramente rotuladas como tal
