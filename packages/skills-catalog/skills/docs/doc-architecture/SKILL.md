---
name: doc-architecture
description: Documenta a arquitetura técnica de um sistema existente, já em produção ou em desenvolvimento avançado, que nunca foi formalmente documentado, funcionando como skill de auditoria e reverse-engineering arquitetural e não de design de sistema novo, gerando `docs/existing-architecture.md` a partir de requisitos, stack tecnológica, contexto de negócio e ADRs já registrados. Use quando o usuário precisar de uma visão geral com diagrama de componentes, responsabilidades, fluxo de dados principal, dependências externas e trade-offs de um sistema que já roda em produção. Também aciona em 'documentar arquitetura existente', 'reverse engineering arquitetural', 'auditoria de arquitetura'. NÃO use para projetar a arquitetura de um sistema novo (isso é a skill `sdlc/architecture`) nem para registrar uma decisão pontual (isso é doc-adr).
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: 2.0.0
---

# Skill: Arquitetura Técnica

## Quando usar

- Quando o usuário precisar de uma visão geral com diagrama de componentes, responsabilidades, fluxo de dados principal, dependências externas e trade-offs de um sistema que já roda em produção.
- Também aciona em pedidos como "documentar arquitetura existente", "reverse engineering arquitetural" ou "auditoria de arquitetura".

## Quando NÃO usar

- Para projetar a arquitetura de um sistema novo (isso é a skill `sdlc/architecture`).
- Para registrar uma decisão pontual de arquitetura (isso é a skill doc-adr).

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Architecture |
| Categoria | docs |
| Nível mínimo Maestro | Praticante |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 2.0.0 |

## Objetivo

Documentar a arquitetura técnica de um **sistema existente** — aquele que já está em produção ou em desenvolvimento avançado e nunca foi formalmente documentado. É a skill de auditoria e reverse-engineering arquitetural, não de design. Para definir a arquitetura de um sistema novo, use `skills/sdlc/architecture`.

O output desta skill é `docs/existing-architecture.md` — arquivo separado do `docs/architecture.md` produzido pelo pipeline SDLC, para evitar sobreposição.

## Input

| Campo | Tipo | Obrigatório | Descrição |
|---|---|---|---|
| requisitos | string (Markdown) | Sim | Requisitos funcionais e não funcionais do sistema |
| stack_tecnologica | string | Sim | Linguagens, frameworks, bancos de dados, serviços de nuvem e ferramentas adotadas |
| contexto_negocio | string | Sim | Domínio de negócio, bounded contexts e principais entidades do sistema |
| adrs_existentes | string (Markdown) | Não | ADRs já registrados que registram decisões de arquitetura relevantes |
| restricoes | lista de strings | Não | Restrições de performance, segurança, custo ou compliance que moldam a arquitetura |

## Output

- **Formato:** Markdown
- **Arquivo sugerido:** `docs/existing-architecture.md` (distinto de `docs/architecture.md` produzido por `sdlc/architecture`)
- **Campos obrigatórios:** visão geral, diagrama de componentes (ASCII ou referência externa), responsabilidade de cada componente, fluxo de dados principal, dependências externas, separação de camadas, trade-offs documentados

## Prompt base

```
You are a specialized AI assistant for software documentation.
Generate a technical architecture document based on the provided context.

Structure:
1. OVERVIEW: System purpose, architectural style (monolith, microservices, event-driven, serverless) and key quality attributes (scalability, reliability, maintainability)

2. COMPONENT DIAGRAM: ASCII diagram or reference to external tool (Mermaid, C4 Model, PlantUML). Each component in a box with its name and one-line responsibility.

3. COMPONENTS: For each component:
   - Name
   - Responsibility (Single Responsibility Principle: one clear, bounded job)
   - Technology
   - Interfaces (what it exposes and what it consumes)

4. DATA FLOW: Step-by-step narrative of how data moves through the system for the main use case

5. EXTERNAL DEPENDENCIES: Third-party services, APIs and databases with justification for each

6. LAYER SEPARATION: How the system separates concerns (presentation, application, domain, infrastructure)

7. TRADE-OFFS: What was sacrificed for what (consistency vs availability, simplicity vs flexibility)

Apply Clean Architecture, DDD and Event-Driven principles where applicable. Reference existing ADRs when relevant.

Language: Brazilian Portuguese
```

## Anti-padrões

**Anti-padrão ❌:** Descrever a arquitetura sem nenhum diagrama de componentes, apenas com parágrafos de texto corrido explicando o sistema.
**Comportamento correto ✅:** Produzir sempre um diagrama de componentes, em ASCII ou referência a ferramenta como Mermaid ou C4 Model, com cada componente e sua responsabilidade em uma caixa.

**Anti-padrão ❌:** Atribuir a um único componente múltiplas responsabilidades não relacionadas, como "processa pagamento, envia notificação e gera relatório".
**Comportamento correto ✅:** Definir uma responsabilidade única e bem delimitada para cada componente, seguindo o princípio da responsabilidade única, mesmo que isso exija dividir o componente em partes menores no documento.

**Anti-padrão ❌:** Documentar a arquitetura ideal que a equipe gostaria de ter, em vez do sistema que realmente está em produção hoje.
**Comportamento correto ✅:** Auditar e registrar a arquitetura real do sistema existente, incluindo dívidas técnicas e trade-offs assumidos, já que esta skill é de reverse-engineering e não de design de sistema novo.

## Exemplo prático

**Contexto:** Uma transportadora tem um sistema de rastreamento de encomendas que já opera em produção há três anos, sem nenhuma documentação de arquitetura formal, e quer auditar o desenho atual antes de planejar uma migração de banco de dados.

**Input de exemplo:**
- `requisitos`: rastrear encomendas em tempo real, notificar o destinatário a cada mudança de status e permitir consulta pública por código de rastreio
- `stack_tecnologica`: API em Java Spring Boot, banco PostgreSQL, fila RabbitMQ para eventos de status, front-end público em React
- `contexto_negocio`: domínio de logística, entidades principais são Encomenda, Rota e EventoDeRastreio
- `adrs_existentes`: nenhum ADR foi registrado até hoje
- `restricoes`: consulta pública precisa responder em menos de 500ms

**Trecho do output esperado:**
```markdown
## 2. COMPONENT DIAGRAM
[App React] --> [API Gateway] --> [Serviço de Rastreamento (Spring Boot)]
[Serviço de Rastreamento] --> [PostgreSQL]
[Serviço de Rastreamento] --> [RabbitMQ] --> [Worker de Notificação]

## 3. COMPONENTS
### Serviço de Rastreamento
- Responsabilidade: expor consulta pública de status de encomenda e registrar eventos de rastreio
- Tecnologia: Java 17, Spring Boot 3
- Interfaces: expõe REST `/tracking/{codigo}`; consome eventos de rota publicados pelo sistema de logística de transporte

## 7. TRADE-OFFS
- Consistência vs. disponibilidade: eventos de rastreio são processados de forma assíncrona via RabbitMQ, então a consulta pública pode exibir o penúltimo status por alguns segundos em troca de não bloquear a escrita durante picos de tráfego
```

## Critério de sucesso

- [ ] Há um diagrama de componentes (ASCII ou referência a ferramenta externa como Mermaid ou C4)
- [ ] Cada componente tem responsabilidade definida seguindo o princípio da responsabilidade única
- [ ] As dependências entre componentes são explícitas, justificadas e representadas no diagrama
- [ ] As camadas do sistema estão claramente separadas com regras de dependência definidas
- [ ] Os trade-offs arquiteturais estão documentados: o que foi sacrificado e por quê

## Boas práticas verificadas

- [ ] Clean Architecture: dependências apontam para dentro (domínio não depende de infraestrutura)
- [ ] DDD: bounded contexts estão identificados quando o domínio é complexo
- [ ] Event-Driven: eventos de domínio estão documentados quando o sistema usa mensageria
- [ ] Observabilidade: logging, métricas e tracing estão mencionados como requisitos arquiteturais
- [ ] O documento referencia os ADRs que justificam as decisões arquiteturais relevantes
