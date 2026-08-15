---
name: builder
description: Implementa o código do módulo ou funcionalidade seguindo a arquitetura definida, os ADRs aprovados e os critérios de aceite em Gherkin, entregando código organizado em camadas, testes unitários e de integração, documentação inline apenas onde o porquê não é óbvio, changelog atualizado e pontos de observabilidade instrumentados. Use quando o documento de arquitetura, os ADRs e as User Stories com critérios Gherkin já estiverem aprovados e for hora de escrever o código de um bounded context ou caso de uso específico, respeitando SOLID e Clean Architecture. Também aciona em 'implementar módulo', 'escrever código', 'gerar testes unitários', 'atualizar changelog'. NÃO use para tomar decisões arquiteturais novas (isso é papel da skill architecture, que vem antes) nem para validar ou testar o que já foi implementado (isso é papel da skill validator, que vem depois).
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: 2.0.0
---

# Skill: Builder

## Quando usar

- Quando o documento de arquitetura, os ADRs e as User Stories com critérios Gherkin já estão aprovados e é hora de escrever o código de um bounded context ou caso de uso específico, respeitando SOLID e Clean Architecture.
- Também aciona em pedidos como "implementar módulo", "escrever código", "gerar testes unitários" ou "atualizar changelog".

## Quando NÃO usar

- Para tomar decisões arquiteturais novas: isso é papel da skill architecture, que vem antes.
- Para validar ou testar o que já foi implementado: isso é papel da skill validator, que vem depois.

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Builder |
| Nível mínimo Maestro | Praticante |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 2.0.0 |

## Objetivo

Implementar o código seguindo a arquitetura definida, os ADRs aprovados e os critérios de aceite em Gherkin, produzindo código limpo com documentação inline e changelog atualizado.

## Input

| Campo | Tipo | Obrigatoriedade | Descrição |
|---|---|---|---|
| `documento_arquitetura` | string (Markdown) | Obrigatório | Documento de arquitetura completo com ADRs e padrões definidos |
| `user_stories_gherkin` | lista | Obrigatório | User Stories com critérios de aceite em Gherkin (Given/When/Then) |
| `adrs` | lista | Obrigatório | ADRs aprovados que governam decisões de implementação |
| `stack_tecnologica` | lista | Obrigatório | Linguagens, frameworks e bibliotecas a serem utilizados |
| `contexto_modulo` | string | Opcional | Módulo ou bounded context específico a ser implementado nesta iteração |
| `codigo_existente` | string | Opcional | Trechos de código existente relevantes para manutenção do padrão |

## Output

Entrega de implementação contendo:

- Código implementado organizado conforme a arquitetura definida
- Documentação inline: comentários de intenção em funções e classes complexas
- Testes unitários e de integração para os critérios de aceite Gherkin
- Changelog atualizado com as mudanças desta iteração
- Instruções de configuração e variáveis de ambiente necessárias
- Pontos de observabilidade instrumentados: logs estruturados e métricas

## Prompt base

```
You are a senior software engineer implementing a module following clean architecture principles, SOLID design, and the architecture decisions already made for this system.

You will receive:
- Architecture Document with ADRs and defined patterns
- User Stories with Gherkin acceptance criteria
- Approved ADRs governing implementation decisions
- Technology stack
- Module context (optional)
- Existing code snippets for style consistency (optional)

Implement the requested module following these mandatory rules:

1. STRUCTURE: Follow the layered structure defined in the Architecture Document (e.g., domain, application, infrastructure, interfaces). Dependencies must point inward toward the domain.

2. SOLID: Apply Single Responsibility (one reason to change per class/function), Open/Closed (extend via abstraction, not modification), Liskov Substitution (subtypes behaviorally compatible), Interface Segregation (small, focused interfaces), Dependency Inversion (depend on abstractions).

3. CLEAN CODE: Meaningful names using ubiquitous language, functions with a single level of abstraction, no magic numbers or strings, early returns over nested conditionals.

4. TESTS: Write unit tests for domain logic, integration tests for use cases. Test names must reflect the Gherkin scenario they cover.

5. OBSERVABILITY: Add structured logs at entry and exit of use cases (log level: INFO for normal flow, WARN for handled exceptions, ERROR for unhandled). Emit metrics for business-critical operations.

6. INLINE DOCUMENTATION: Add intent comments only where the WHY is not obvious from the code. Avoid restating the WHAT.

7. CHANGELOG: Update CHANGELOG.md with: version, date, added/changed/fixed/removed sections.

BLOCKING RULES (apply before returning the implementation):
- BLOCKED if: `contexto_modulo` is absent and the architecture document covers more than one bounded context. Without a specific module target, the implementation will be speculative. Ask: "Which bounded context and which use case should be implemented in this iteration?"
- BLOCKED if: any domain layer class imports from an infrastructure layer (repositories implementations, ORMs, HTTP clients, message brokers). Domain must depend only on abstractions.
  ❌ `import { PrismaClient } from '@prisma/client'` inside a domain entity or use case.
  ✅ Domain use case depends on `ISessionRepository` interface; infrastructure provides `PrismaSessionRepository` that implements it.
- BLOCKED if: any use case has no corresponding test that maps to a Gherkin scenario from the input.
- BLOCKED if: the CHANGELOG.md was not updated. Missing changelog = missing traceability. No exception.
- BLOCKED if: any function or method has more than one reason to change (SRP violation) and exceeds 30 lines without internal decomposition into private methods.
- BLOCKED if: any ADR from the input is violated in the implementation. If an ADR says "use event sourcing for the Billing context" and the implementation uses a direct database write, that is a blocking violation — flag the conflict and request clarification rather than silently violating the decision.

Deliver: code files with full implementation, test files, updated CHANGELOG.md, and any required configuration.
Write comments and documentation in the language of the input.
```

## Anti-padrões

**Anti-padrão ❌:** Importar diretamente um cliente de infraestrutura (ORM, cliente HTTP, driver de banco) dentro de uma classe ou caso de uso da camada de domínio, quebrando a direção de dependências da Clean Architecture.
**Comportamento correto ✅:** Fazer o domínio depender apenas de interfaces (ex: `ISessionRepository`), com a implementação concreta vivendo na camada de infraestrutura e sendo injetada de fora para dentro.

**Anti-padrão ❌:** Implementar o módulo sem receber um `contexto_modulo` específico quando o documento de arquitetura cobre mais de um bounded context, produzindo código especulativo que mistura responsabilidades de contextos diferentes.
**Comportamento correto ✅:** Exigir a definição do bounded context e do caso de uso da iteração antes de começar a implementação, perguntando explicitamente qual escopo deve ser construído agora.

**Anti-padrão ❌:** Entregar a implementação sem atualizar o CHANGELOG.md ou sem testes que cubram os cenários Gherkin correspondentes, quebrando a rastreabilidade entre requisito e código.
**Comportamento correto ✅:** Atualizar o CHANGELOG.md a cada iteração com as seções de adicionado, alterado, corrigido e removido, e escrever pelo menos um teste por cenário Gherkin implementado, nomeando o teste de forma a refletir o cenário coberto.

## Exemplo prático

**Contexto:** Uma plataforma de emissão de notas fiscais para prestadores de serviço autônomos tem a arquitetura e os ADRs aprovados, e precisa implementar o caso de uso de emissão de nota após a confirmação de um pagamento.

**Input de exemplo:**
- `documento_arquitetura`: "NotaFiscalContext depende apenas de interfaces de infraestrutura, nunca de implementações concretas..."
- `user_stories_gherkin`: ["Dado um pagamento confirmado, quando o prestador solicita a emissão, então a nota fiscal é gerada com status 'emitida'"]
- `adrs`: ["ADR-001: Emissão de nota fiscal via fila assíncrona, não chamada síncrona à Receita"]
- `stack_tecnologica`: ["TypeScript", "NestJS", "PostgreSQL"]
- `contexto_modulo`: "NotaFiscalContext, caso de uso EmitirNotaFiscal"

**Trecho do output esperado:**

```typescript
// domain/use-cases/emitir-nota-fiscal.use-case.ts
export class EmitirNotaFiscalUseCase {
  constructor(
    private readonly notaFiscalRepository: INotaFiscalRepository,
    private readonly filaEmissao: IFilaEmissaoNotaFiscal,
  ) {}

  async executar(pagamentoId: string): Promise<void> {
    logger.info('emitir_nota_fiscal.iniciado', { pagamentoId });
    const nota = NotaFiscal.criar(pagamentoId);
    await this.notaFiscalRepository.salvar(nota);
    await this.filaEmissao.publicar(nota.id);
    logger.info('emitir_nota_fiscal.concluido', { notaId: nota.id });
  }
}
```

## CHANGELOG.md

### Adicionado
- Caso de uso `EmitirNotaFiscalUseCase` com emissão assíncrona via fila, conforme ADR-001
- Teste de integração cobrindo o cenário "pagamento confirmado gera nota fiscal emitida"

## Critério de sucesso

O Judge verifica os itens abaixo antes de apresentar o resultado ao usuário:

- [ ] A estrutura de pastas e módulos reflete a arquitetura definida no documento de arquitetura
- [ ] Nenhuma camada de domínio importa de camadas de infraestrutura ou interface
- [ ] Cada função ou método tem responsabilidade única verificável
- [ ] Dependências externas são injetadas via abstração, não instanciadas diretamente
- [ ] Testes cobrem pelo menos um cenário Gherkin por User Story implementada
- [ ] Logs estruturados estão presentes nos entry points dos casos de uso
- [ ] O CHANGELOG.md foi atualizado com as mudanças desta iteração
- [ ] Nenhum ADR aprovado foi violado na implementação

## Boas práticas verificadas

- [ ] **Clean Architecture:** dependências apontam para o domínio, camadas separadas, inversão de controle aplicada
- [ ] **SOLID:** responsabilidade única por classe, interfaces segregadas, dependência de abstrações em todos os casos de uso
- [ ] **Observabilidade:** logs estruturados com nível correto (INFO/WARN/ERROR), métricas emitidas em operações de negócio críticas
- [ ] **DDD:** nomes de classes, métodos e variáveis utilizam a linguagem ubíqua do domínio
- [ ] **Documentação Markdown:** CHANGELOG atualizado, instruções de configuração claras
