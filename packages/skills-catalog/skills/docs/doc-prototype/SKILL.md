---
name: doc-prototype
description: Gera o roteiro de prototipagem navegável a partir de um mockup aprovado, especificando mapa de interatividade por tela (o que é clicável e o que é estático), comportamento de cada interação, animações e transições, fluxos cobertos com a hipótese que cada um valida, e o roteiro de sessão de teste com usuários. Use quando já existir `mockup_aprovado`, `user_stories_priorizadas` e `cenarios_validacao` definidos, para planejar a validação de hipóteses de produto com usuários reais antes de implementar código. Também aciona em 'protótipo navegável', 'roteiro de teste com usuário', 'mapa de interatividade', 'sessão de usabilidade'. NÃO use para especificar cores, tipografia e estados visuais dos componentes (isso é doc-mockup, pré-requisito obrigatório) nem para levantar requisitos funcionais do sistema.
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: 1.1.0
---

# Skill: Protótipo

## Quando usar

- Quando já existir um mockup aprovado, User Stories priorizadas e cenários de validação definidos, para planejar a validação de hipóteses com usuários reais antes de implementar código.
- Também aciona em pedidos como "protótipo navegável", "roteiro de teste com usuário", "mapa de interatividade" ou "sessão de usabilidade".

## Quando NÃO usar

- Para especificar cores, tipografia e estados visuais dos componentes (use doc-mockup, pré-requisito obrigatório desta skill).
- Para levantar requisitos funcionais do sistema.

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Design |
| Categoria | docs |
| Nível mínimo Maestro | Praticante |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 1.1.0 |

## Objetivo

Gerar o roteiro de prototipagem navegável, especificando quais fluxos cobrir, o que deve ser interativo, o comportamento de cada interação e as animações e transições necessárias para validar as hipóteses centrais do produto com usuários reais.

## Input

| Campo | Tipo | Obrigatório | Descrição |
|---|---|---|---|
| mockup_aprovado | string (Markdown) | Sim | Especificação visual completa das telas, com componentes e estados definidos |
| user_stories_priorizadas | lista de strings | Sim | Lista de User Stories ordenadas por prioridade para determinar quais fluxos o protótipo deve cobrir |
| cenarios_validacao | lista de strings | Sim | Cenários que serão testados com usuários: hipóteses a validar e métricas de sucesso |
| ferramenta_prototipagem | enum: Figma | InVision | Marvel | Axure | Não | Ferramenta onde o protótipo será construído (Figma, InVision, Marvel, Axure) |

## Output

- **Formato:** Markdown
- **Arquivo sugerido:** `docs/prototype-script.md`
- **Campos obrigatórios:** lista de fluxos cobertos, mapa de interatividade por tela (o que é clicável e o que é estático), comportamento de cada interação, especificação de animações e transições, roteiro de sessão de teste com usuários

## Prompt base

```
You are a specialized AI assistant for software documentation.
Generate a prototyping script based on the approved mockup and prioritized User Stories.

Structure the output in three parts:

1. INTERACTION MAP (per screen):
   - Clickable elements: what happens when each is clicked
   - Static elements: what is display-only
   - Transitions: animation type (fade, slide, push) and duration
   - Scroll and gestures: when applicable

2. COVERED FLOWS:
   - Flow name
   - Start screen
   - Steps sequence
   - End screen
   - Hypothesis being validated

3. TEST SESSION SCRIPT:
   - Context presented to the participant
   - Tasks to complete (without revealing the expected path)
   - Observation criteria: what to note during the session
   - Success metrics: how to determine if the hypothesis was validated

Language: Brazilian Portuguese
```

## Anti-padrões

**Anti-padrão ❌:** Especificar uma transição apenas como "com animação suave", sem indicar o tipo (fade, slide, push) nem a duração em milissegundos.
**Comportamento correto ✅:** Descrever cada transição com tipo e duração concretos, como "slide horizontal, 300ms, easing ease-out", conforme exige o mapa de interatividade.

**Anti-padrão ❌:** Redigir tarefas do roteiro de teste que já indicam o caminho esperado, como "clique no botão azul no canto superior direito para finalizar a compra", induzindo o participante em vez de observar seu comportamento natural.
**Comportamento correto ✅:** Formular tarefas de forma neutra, descrevendo o objetivo a alcançar sem revelar o caminho, para que a sessão realmente valide a hipótese de usabilidade.

**Anti-padrão ❌:** Cobrir apenas o fluxo de sucesso (happy path) no roteiro de prototipagem, ignorando como o usuário reage a erros de validação ou estados vazios.
**Comportamento correto ✅:** Incluir também fluxos de erro no mapa de interatividade, garantindo que o protótipo valide como o produto se comporta quando algo dá errado, não só quando tudo funciona.

## Exemplo prático

**Contexto:** um aplicativo de delivery de comida quer validar com usuários reais se o novo fluxo de finalização de pedido reduz o abandono no carrinho, antes de implementar qualquer código.

**Input de exemplo:**
- `mockup_aprovado`: "Especificação visual da tela de checkout: campo de endereço, seleção de forma de pagamento, botão 'Confirmar pedido', com estados normal e erro documentados"
- `user_stories_priorizadas`: ["Como cliente, quero confirmar meu pedido em menos de 3 toques", "Como cliente, quero saber o tempo estimado de entrega antes de pagar"]
- `cenarios_validacao`: ["Hipótese: reduzir os campos do checkout de 6 para 3 aumenta a taxa de conclusão do pedido em pelo menos 15%"]
- `ferramenta_prototipagem`: Figma

**Trecho do output esperado:**
```
### Fluxo: Finalização de pedido

Tela inicial: Carrinho
Sequência: Carrinho, Endereço de entrega, Forma de pagamento, Confirmação
Tela final: Pedido confirmado
Hipótese validada: reduzir os campos do checkout de 6 para 3 aumenta a taxa de conclusão em pelo menos 15%

### Roteiro de sessão de teste

Tarefa 1: finalize um pedido de uma pizza grande de calabresa para entrega no seu endereço cadastrado.
Critério de observação: quantos toques o participante usa até a confirmação, e em qual etapa hesita.
Métrica de sucesso: o participante conclui o pedido em até 3 toques sem pedir ajuda.
```

## Critério de sucesso

- [ ] Os fluxos críticos do produto estão cobertos, priorizando as User Stories de maior valor
- [ ] Cada interação tem comportamento definido: o que acontece ao clicar, digitar ou deslizar
- [ ] O protótipo é suficiente para validar as hipóteses centrais sem precisar implementar código
- [ ] O roteiro de sessão de teste tem tarefas formuladas sem induzir o caminho esperado
- [ ] Animações e transições têm tipo e duração especificados (não apenas "com animação suave")

## Boas práticas verificadas

- [ ] O protótipo cobre fluxos de erro além dos fluxos de sucesso (happy path)
- [ ] Elementos estáticos estão claramente distinguidos dos interativos no mapa de interatividade
- [ ] Hipóteses são declaradas antes da sessão, não inferidas após observação
- [ ] Roteiro de teste é neutro e não direciona o participante para a solução esperada
- [ ] Métricas de sucesso são observáveis e mensuráveis, não subjetivas
