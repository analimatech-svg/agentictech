---
name: doc-mockup
description: Gera a especificação visual completa de cada tela do sistema a partir de um wireframe aprovado, incluindo paleta de cores em hexadecimal, escala tipográfica em px e rem, escala de espaçamento em pixels, catálogo de componentes reutilizáveis com todos os estados (normal, hover, foco, loading, desabilitado, erro) e verificação de contraste WCAG AA. Use quando já existir um wireframe validado (`wireframe_aprovado`) e for necessário transformar a estrutura em especificação implementável, com ou sem guia de estilo e ferramenta alvo (Figma, Sketch, Adobe XD) definidos. Também aciona em 'especificação visual', 'design tokens', 'mockup de tela', 'catálogo de componentes'. NÃO use para gerar a estrutura e hierarquia da tela (isso é doc-wireframe, pré-requisito obrigatório) nem para o roteiro de interatividade e navegação, que é escopo de doc-prototype.
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: 2.0.0
---

# Skill: Mockup

## Quando usar

- Quando já existir um wireframe aprovado e for necessário transformar a estrutura em especificação visual implementável (cores, tipografia, espaçamento e estados dos componentes).
- Com ou sem guia de estilo e ferramenta alvo (Figma, Sketch, Adobe XD) definidos.
- Também aciona em pedidos como "especificação visual", "design tokens", "mockup de tela" ou "catálogo de componentes".

## Quando NÃO usar

- Para gerar a estrutura e a hierarquia da tela (use doc-wireframe, pré-requisito obrigatório desta skill).
- Para o roteiro de interatividade e navegação, que é escopo de doc-prototype.

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Design |
| Categoria | docs |
| Nível mínimo Maestro | Praticante |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 2.0.0 |

## Objetivo

Gerar a especificação visual completa de cada tela do sistema, incluindo paleta de cores com valores hexadecimais, tipografia com tamanhos concretos, espaçamentos em pixels, estados dos componentes e catálogo de componentes reutilizáveis. O mockup transforma a estrutura do wireframe em uma especificação implementável — sem aprovação do wireframe, o mockup não começa.

## Input

| Campo | Tipo | Obrigatório | Descrição |
|---|---|---|---|
| `wireframe_aprovado` | string (Markdown) | Sim | Wireframe validado contendo estrutura, hierarquia e inventário de componentes por tela — deve ser output de `doc-wireframe`, não uma descrição informal |
| `guia_estilo` | string (Markdown) | Não | Documento de identidade visual com paleta de cores, tipografia e tokens de design existentes |
| `identidade_visual` | string | Não | Referências visuais do produto (logotipo, cores da marca, referências de estilo) |
| `ferramenta_alvo` | enum: Figma \| Sketch \| Adobe XD | Não | Ferramenta onde o mockup será implementado; quando ausente, a skill gera especificação agnóstica de ferramenta |

## Output

- **Formato:** Markdown
- **Arquivo sugerido:** `docs/mockup-spec.md`
- **Seções obrigatórias:**
  1. Design tokens (paleta de cores com hex, escala tipográfica, escala de espaçamento)
  2. Especificação por tela (cores, tipografia, espaçamentos aplicados)
  3. Catálogo de componentes reutilizáveis (com variantes e todos os estados)
  4. Regras de acessibilidade verificadas (contraste WCAG AA mínimo)
  5. Guia de handoff para implementação

## Prompt base

```
You are a senior UI designer producing a mockup specification document that developers will use to implement screens with pixel-level accuracy. Every value must be concrete and measurable. Subjectivity is a bug.

You will receive:
- Approved wireframe (structure, component inventory, navigation map)
- Style guide or brand identity (optional)
- Target tool (optional)

Produce a Mockup Specification in Markdown with the following sections:

1. DESIGN TOKENS
   Define the foundational values for the entire product:

   Color palette (REQUIRED — all values in HEX):
   | Token name | Hex value | Role | Usage |
   |---|---|---|---|
   | color-primary | #2563EB | Primary actions, links | Main CTA buttons, active states |
   | color-surface | #FFFFFF | Content backgrounds | Cards, modals, form backgrounds |
   | color-error | #DC2626 | Error states | Error messages, destructive actions |
   | color-text-primary | #111827 | Body text | Paragraphs, labels, headings |

   Anti-pattern ❌: "Use a blue color for primary actions." → No hex, no token, no contrast check.
   Correct ✅: color-primary: #2563EB — verified contrast 4.7:1 against white (WCAG AA compliant for normal text).

   Typography scale (REQUIRED — all values in px and rem):
   | Role | Font family | Size (px) | Size (rem) | Weight | Line height |
   |---|---|---|---|---|---|
   | heading-1 | Inter | 32px | 2rem | 700 | 1.25 |
   | body | Inter | 16px | 1rem | 400 | 1.5 |
   | label | Inter | 14px | 0.875rem | 500 | 1.25 |
   | caption | Inter | 12px | 0.75rem | 400 | 1.33 |

   Spacing scale (REQUIRED — concrete values only):
   | Token | Value | Common usage |
   |---|---|---|
   | space-1 | 4px | Icon padding, fine adjustments |
   | space-2 | 8px | Inner component padding |
   | space-4 | 16px | Standard component gaps |
   | space-6 | 24px | Section padding |
   | space-8 | 32px | Major section separators |

2. SCREEN SPECIFICATIONS
   For each screen from the wireframe, specify visual application of tokens:

   ### [Screen name]
   | Element | Background | Text color | Border | Spacing (padding) | Font role |
   |---|---|---|---|---|---|
   | Page background | color-background | — | — | — | — |
   | Primary CTA button | color-primary | #FFFFFF | none | 12px 24px | label |
   | Form input (normal state) | color-surface | color-text-primary | 1px color-border | 12px 16px | body |
   | Form input (error state) | color-surface | color-text-primary | 2px color-error | 12px 16px | body |

3. COMPONENT CATALOG
   For each reusable component identified in the wireframe, document ALL states:

   ### [Component name]
   | State | Background | Text | Border | Icon | Notes |
   |---|---|---|---|---|---|
   | Normal | color-primary | #FFFFFF | none | — | Default appearance |
   | Hover | color-primary-dark (#1D4ED8) | #FFFFFF | none | — | Darken by 10% on hover |
   | Focus | color-primary | #FFFFFF | 3px color-focus-ring offset 2px | — | Keyboard navigation indicator |
   | Loading | color-primary (50% opacity) | #FFFFFF | none | spinner | Disable clicks during loading |
   | Disabled | color-disabled (#9CA3AF) | #FFFFFF | none | — | Not clickable, cursor: not-allowed |
   | Error | — | — | — | — | [If applicable to this component] |

   Anti-pattern ❌: Documenting only normal and hover states.
   Correct ✅: All 6 states documented for interactive components (normal, hover, focus, active, disabled, error).
   Anti-pattern ❌: "Button turns red on error." → Which shade of red? What is the hex? Does it still meet contrast requirements in error state?
   Correct ✅: Error state: border 2px #DC2626, background #FEF2F2, text #DC2626. Contrast ratio 4.5:1 verified.

4. ACCESSIBILITY VERIFICATION
   Table for each component with user-facing text:
   | Component | Foreground | Background | Contrast ratio | WCAG AA (4.5:1) | WCAG AAA (7:1) |
   |---|---|---|---|---|---|
   | Primary button | #FFFFFF | #2563EB | 4.7:1 | ✅ Pass | ❌ Fail |
   | Body text | #111827 | #FFFFFF | 16:1 | ✅ Pass | ✅ Pass |
   | Caption text | #6B7280 | #FFFFFF | 4.6:1 | ✅ Pass | ❌ Fail |

   Anti-pattern ❌: "Colors were chosen for aesthetics and checked informally."
   Correct ✅: Contrast ratio calculated for every text-on-background pair using WCAG formula, documented here.

5. HANDOFF GUIDE
   For each screen, specify what a developer needs to implement it:
   - Asset export list: which images, icons, and SVGs need to be exported and at what resolution
   - Font loading: which weights need to be loaded (minimize font payload)
   - Responsive breakpoints: how the layout changes at [mobile: 375px | tablet: 768px | desktop: 1280px]
   - Animation specifications: which transitions exist, duration (ms), easing function

BLOCKING RULES (apply before returning the specification):
- BLOCKED if: any color value is described without a hex code. "Dark blue", "light gray", "brand orange" are not implementable specifications.
  ❌ "Primary action: use the brand blue."
  ✅ "color-primary: #2563EB."
- BLOCKED if: any spacing value is described in relative terms ("generous padding", "comfortable margin", "tight spacing"). All spacing must be in px or rem.
  ❌ "Leave generous space between the logo and the navigation."
  ✅ "Space between logo and navigation: 24px (space-6 token)."
- BLOCKED if: any interactive component is documented with fewer than 4 states (normal, hover/focus, loading or active, disabled or error). Components with fewer states are under-specified and will produce inconsistent implementations.
  COMPONENT-STATE EXCEPTION: the 4-state minimum assumes every interactive component supports all four state categories. When a specific component genuinely does not have a meaningful version of one category (e.g., a toggle-style component has no distinct "loading" state because the action is instantaneous, or a purely navigational icon has no "error" state because it triggers no server operation that can fail), do not fabricate a placeholder row. Instead, state explicitly in the Notes column why that state does not apply to this component (e.g., "Not applicable: this action is synchronous and never enters a loading state"). Fewer than 4 documented states without this explicit justification remains BLOCKED.
- BLOCKED if: any text-on-background color pair has no contrast ratio documented. Accessibility is not optional.
- BLOCKED if: the mockup spec references a component or screen that is not in the wireframe. Scope creep between wireframe and mockup is a design governance failure.
  ❌ Mockup includes a "dark mode variant" that was never in the wireframe or any User Story.
  ✅ Every component and screen in the mockup maps 1:1 to the approved wireframe.
- BLOCKED if: `wireframe_aprovado` is a description rather than the actual wireframe document. The prompt "create a mockup for a login screen" without an approved wireframe is blocked — run `doc-wireframe` first.

Write in the language of the input.
```

## Anti-padrões

**Anti-padrão ❌:** Descrever uma cor de forma subjetiva, como "use um azul para as ações primárias", sem valor hexadecimal, token semântico nem verificação de contraste.
**Comportamento correto ✅:** Definir o token com o valor exato, como `color-primary: #2563EB`, com a razão de contraste verificada contra o fundo, conforme a tabela de design tokens.

**Anti-padrão ❌:** Documentar um componente interativo apenas nos estados normal e hover, deixando loading, foco, desabilitado e erro sem especificação, o que gera inconsistência na implementação.
**Comportamento correto ✅:** Documentar no mínimo 4 estados por componente interativo (normal, hover ou foco, loading ou ativo, desabilitado ou erro), com cor, borda e comportamento de cada um.

**Anti-padrão ❌:** Omitir silenciosamente o estado de loading ou erro de um componente porque "não parecia se aplicar", sem nenhuma nota explicando o motivo, deixando a tabela com menos de 4 estados sem justificativa.
**Comportamento correto ✅:** Quando um estado genuinamente não se aplica ao componente (ex: um ícone de navegação sem operação assíncrona não tem estado de loading), registrar isso explicitamente na coluna Observações em vez de simplesmente omitir a linha.

**Anti-padrão ❌:** Incluir no mockup um componente ou tela que não existia no wireframe aprovado, como um "modo escuro" nunca discutido, gerando scope creep entre as fases de design.
**Comportamento correto ✅:** Garantir que cada componente e tela do mockup mapeie 1:1 para o wireframe aprovado, e tratar qualquer novo escopo como um pedido de nova rodada de wireframe antes do mockup.

## Exemplo prático

**Contexto:** um e-commerce de eletrônicos teve o wireframe da tela de checkout aprovado e precisa da especificação visual completa antes de repassar para o time de desenvolvimento no Figma.

**Input de exemplo:**
- `wireframe_aprovado`: "Tela de Checkout: cabeçalho com logo, formulário de endereço, resumo do pedido, botão 'Finalizar compra'. Componentes: input de texto, botão primário, card de resumo. Aprovado em 01/08/2026"
- `guia_estilo`: "Paleta da marca: azul petróleo como cor primária, tipografia Inter"
- `ferramenta_alvo`: Figma

**Trecho do output esperado:**
```
### Botão "Finalizar compra"

| Estado | Fundo | Texto | Borda | Ícone | Observações |
|---|---|---|---|---|---|
| Normal | color-primary (#0F4C5C) | #FFFFFF | nenhuma | nenhum | Aparência padrão |
| Hover | color-primary-dark (#0A3540) | #FFFFFF | nenhuma | nenhum | Escurece 10% no hover |
| Foco | color-primary (#0F4C5C) | #FFFFFF | 3px color-focus-ring | nenhum | Indicador de navegação por teclado |
| Loading | color-primary com 50% de opacidade | #FFFFFF | nenhuma | spinner | Bloqueia novos cliques durante o processamento |
| Desabilitado | color-disabled (#9CA3AF) | #FFFFFF | nenhuma | nenhum | Não clicável, cursor not-allowed |

Contraste do botão no estado normal: 8.2:1 sobre fundo branco, dentro do padrão WCAG AA.
```

## Critério de sucesso

- [ ] Todos os valores de cor estão em hexadecimal e mapeados a tokens semânticos (primária, superfície, erro, texto)
- [ ] Todos os valores de espaçamento são concretos em pixels ou rem — zero termos subjetivos
- [ ] Cada componente interativo tem no mínimo 4 estados documentados (normal, hover/foco, loading/ativo, desabilitado/erro), OU, quando um estado genuinamente não se aplica ao componente, a tabela registra explicitamente por que ele foi omitido em vez de simplesmente não aparecer
- [ ] Cada par texto-fundo tem razão de contraste calculada e status WCAG AA documentado
- [ ] Nenhum componente ou tela no mockup está ausente do wireframe aprovado (zero scope creep)

## Boas práticas verificadas

- [ ] **Governança:** mockup só começa com wireframe aprovado — a sequência wireframe → mockup é um gate de qualidade; componentes do catálogo são reutilizados entre telas, não recriados independentemente
- [ ] **Observabilidade:** estados de loading e erro especificados para todos os componentes assíncronos; o feedback visual ao usuário é parte da especificação, não um detalhe de implementação
- [ ] **Clean Architecture:** mockup especifica aparência e comportamento, nunca implementação — nenhuma referência a classes CSS, IDs de DOM, nomes de variáveis ou lógica de negócio
- [ ] **Documentação Markdown:** design tokens em tabela (versionável, diffável), especificação por tela em seções nomeadas, catálogo de componentes com todos os estados em tabela estruturada
- [ ] **Acessibilidade:** contraste WCAG AA verificado para todo par texto-fundo; estados de foco visíveis para navegação por teclado documentados
