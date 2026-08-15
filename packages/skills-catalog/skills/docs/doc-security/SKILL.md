---
name: doc-security
description: Gera o documento de segurança do sistema cobrindo classificação de dados sensíveis, modelo de ameaças avaliado contra o OWASP Top 10, superfície de ataque, controles implementados por ameaça, fluxo de autenticação e autorização, e política de acesso seguindo o princípio do menor privilégio. Use na fase de Architecture quando houver `arquitetura_tecnica`, `dados_tratados`, `fluxo_autenticacao` e `fluxo_autorizacao` definidos, com ou sem requisitos de `compliance` como LGPD, GDPR ou PCI-DSS. Também aciona em 'documento de segurança', 'modelo de ameaças', 'OWASP Top 10', 'política de acesso', 'menor privilégio'. NÃO use para levantar requisitos funcionais e não funcionais gerais do sistema (isso é doc-requirements, que pode referenciar RNFs de segurança) nem para o plano de rollback em caso de incidente.
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: 1.1.0
---

# Skill: Segurança

## Quando usar

- Na fase de Architecture, quando já existirem arquitetura técnica, dados tratados e os fluxos de autenticação e autorização definidos, com ou sem requisitos de compliance como LGPD, GDPR ou PCI-DSS.
- Quando o pedido mencionar documento de segurança, modelo de ameaças, OWASP Top 10, política de acesso ou princípio do menor privilégio.

## Quando NÃO usar

- Para levantar requisitos funcionais e não funcionais gerais do sistema (use doc-requirements, que pode referenciar RNFs de segurança).
- Para definir o plano de rollback em caso de incidente.

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Architecture |
| Categoria | docs |
| Nível mínimo Maestro | Praticante |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 1.1.0 |

## Objetivo

Gerar o documento de segurança do sistema, cobrindo modelo de ameaças, superfície de ataque, controles implementados, classificação de dados sensíveis e política de acesso, com referência ao OWASP Top 10 e ao princípio do menor privilégio.

## Input

| Campo | Tipo | Obrigatório | Descrição |
|---|---|---|---|
| arquitetura_tecnica | string (Markdown) | Sim | Documento de arquitetura com componentes, fluxo de dados e dependências externas |
| dados_tratados | lista de strings | Sim | Lista dos tipos de dados que o sistema processa, armazena ou transmite |
| fluxo_autenticacao | string | Sim | Como usuários e serviços se autenticam no sistema (JWT, OAuth 2.0, API Key, etc.) |
| fluxo_autorizacao | string | Sim | Como permissões são concedidas e verificadas (RBAC, ABAC, ACL, etc.) |
| compliance | lista de strings | Não | Regulamentações aplicáveis (LGPD, GDPR, PCI-DSS, SOC 2, ISO 27001) |

## Output

- **Formato:** Markdown
- **Arquivo sugerido:** `docs/security.md`
- **Campos obrigatórios:** classificação de dados sensíveis, modelo de ameaças com avaliação OWASP, superfície de ataque, controles implementados por ameaça, fluxo de autenticação e autorização, política de acesso

## Prompt base

```
You are a specialized AI assistant for software documentation.
Generate a security document based on the system architecture and data context.

Structure:
1. DATA CLASSIFICATION: For each data type, assign classification level:
   - Public: no restrictions
   - Internal: for team use only
   - Confidential: restricted access, requires authorization
   - Secret: highest restriction, minimal access, encrypted at rest and in transit

2. THREAT MODEL (OWASP Top 10 evaluation):
   - Evaluate at least 3 relevant threats from OWASP Top 10 for this system context
   - For each: threat description, likelihood (Low/Medium/High), impact (Low/Medium/High), implemented control

   FEWER-THREATS EXCEPTION: only evaluate fewer than 3 threats if, after honest analysis, the system genuinely does not have that many applicable OWASP Top 10 categories (e.g., a static read-only site with no user input, no authentication, and no data persistence may only have 1 or 2 genuinely relevant categories). Do not force a generic, non-applicable threat onto the list just to reach 3 — that produces exactly the anti-pattern this document exists to prevent. When fewer than 3 apply, add one line naming which OWASP categories were considered and ruled out, and why.

3. ATTACK SURFACE: List all entry points (APIs, UIs, webhooks, file uploads, admin panels) with exposure level

4. AUTHENTICATION AND AUTHORIZATION FLOW: Step-by-step description of how a request is authenticated and authorized

5. ACCESS POLICY: Role matrix (who can do what) following least privilege principle

6. SECURITY CONTROLS: Implemented controls per layer (input validation, encryption, rate limiting, audit logging)

Reference: OWASP Top 10, LGPD/GDPR when applicable, principle of least privilege.

Language: Brazilian Portuguese
```

## Anti-padrões

**Anti-padrão ❌:** Classificar todos os dados como "confidencial" por padrão, sem avaliar caso a caso, para "estar seguro". Isso obriga controles de criptografia e acesso restrito até em dados públicos, encarece a implementação e mascara onde o risco real está concentrado.
**Comportamento correto ✅:** Classificar cada tipo de dado individualmente em público, interno, confidencial ou secreto, com justificativa baseada no impacto de exposição, e aplicar o controle proporcional a cada nível.

**Anti-padrão ❌:** Avaliar ameaças genéricas do OWASP Top 10 sem relacioná-las ao contexto real do sistema, por exemplo, listar "Injection" como ameaça relevante em um sistema que não recebe nenhuma entrada de usuário processada por banco de dados.
**Comportamento correto ✅:** Selecionar as ameaças do OWASP Top 10 que de fato se aplicam à arquitetura descrita, com probabilidade, impacto e controle implementado específicos para os fluxos e dados do sistema em análise.

**Anti-padrão ❌:** Forçar uma terceira ameaça pouco relevante só para atingir o número mínimo de três, quando o sistema genuinamente só tem uma ou duas categorias do OWASP Top 10 aplicáveis ao seu contexto real.
**Comportamento correto ✅:** Quando menos de três categorias forem genuinamente relevantes, avaliar apenas essas e registrar explicitamente quais categorias foram consideradas e descartadas, com o motivo, em vez de inflar a lista com uma ameaça artificial.

**Anti-padrão ❌:** Definir a política de acesso como uma lista solta de permissões por pessoa, sem matriz de papéis, resultando em papéis com permissões acumuladas ao longo do tempo que ninguém revisa.
**Comportamento correto ✅:** Documentar a política de acesso como matriz de papéis seguindo o princípio do menor privilégio, em que cada papel tem exatamente as permissões necessárias para sua função, nada além disso.

## Exemplo prático

**Contexto:** Uma clínica de nutrição está lançando um sistema de agendamento de consultas online que armazena histórico alimentar e dados de saúde dos pacientes, e precisa do documento de segurança antes de subir a arquitetura para produção.

**Input de exemplo:**
- `arquitetura_tecnica`: API REST em Node.js, banco PostgreSQL, frontend React consumindo a API via HTTPS, integração com gateway de pagamento externo para cobrança das consultas...
- `dados_tratados`: nome completo e CPF do paciente, histórico alimentar e restrições de saúde, dados de cartão de crédito processados via gateway externo e não armazenados no banco próprio
- `fluxo_autenticacao`: JWT com expiração de 2 horas, emitido após login com e-mail e senha, renovação via refresh token armazenado em cookie HttpOnly
- `fluxo_autorizacao`: RBAC com três papéis, paciente, nutricionista e administrador da clínica
- `compliance`: LGPD

**Trecho do output esperado:**

| Dado | Classificação | Justificativa |
|---|---|---|
| CPF e nome completo do paciente | Confidencial | Identifica diretamente a pessoa, exige controle de acesso e criptografia em repouso |
| Histórico alimentar e restrições de saúde | Secreto | Dado sensível de saúde segundo a LGPD, exige criptografia em trânsito e repouso e acesso restrito ao nutricionista responsável |
| Dados de cartão de crédito | Não armazenado | Processado apenas pelo gateway externo, não trafega nem é persistido pelo sistema da clínica |
| Nome do prato favorito informado no perfil | Público | Não identifica a pessoa isoladamente nem representa risco de exposição |

Ameaça avaliada (OWASP Top 10, A01: Broken Access Control): um nutricionista autenticado consegue, por manipulação de ID na URL, acessar o histórico alimentar de pacientes de outro profissional. Probabilidade: Média. Impacto: Alto. Controle implementado: verificação de propriedade do recurso no backend antes de retornar qualquer histórico, vinculando o ID do paciente ao ID do nutricionista responsável na consulta.

## Critério de sucesso

- [ ] Cada tipo de dado sensível tem classificação definida (público, interno, confidencial ou secreto)
- [ ] O fluxo de autenticação está documentado passo a passo, sem ambiguidade
- [ ] Pelo menos três ameaças relevantes do OWASP Top 10 foram avaliadas com controle implementado, OU, quando o sistema genuinamente não tem tantas categorias aplicáveis, a lista mais curta vem acompanhada da explicação de quais categorias foram consideradas e descartadas, e por quê
- [ ] A política de acesso segue o princípio do menor privilégio: cada papel tem apenas as permissões necessárias
- [ ] A superfície de ataque está mapeada com todos os pontos de entrada do sistema identificados

## Boas práticas verificadas

- [ ] OWASP Top 10: ameaças avaliadas são as mais relevantes para o contexto (não genéricas)
- [ ] Princípio do menor privilégio: nenhum papel tem permissões além do necessário para sua função
- [ ] Dados sensíveis têm controles técnicos especificados: criptografia em repouso e em trânsito
- [ ] Auditoria e rastreabilidade: ações críticas geram logs com identidade, timestamp e resultado
- [ ] Compliance identificado: se LGPD ou GDPR se aplica, base legal de tratamento está documentada
