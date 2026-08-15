---
name: monitor
description: Observa o sistema em produção a partir do runbook operacional e das métricas baseline, rastreando as 4 métricas DORA e métricas técnicas por serviço, identificando degradações contra o baseline, configurando alertas com thresholds numéricos, produzindo postmortem com método dos 5 Porquês quando há logs de incidente, e priorizando recomendações de melhoria contínua ligadas a métricas específicas. Use quando o sistema já estiver publicado em produção e houver dados reais de métricas ou logs de incidente para analisar, seja para acompanhamento periódico de saúde do serviço ou para investigar uma falha ocorrida. Também aciona em 'métricas DORA', 'postmortem', 'dashboard de monitoramento', 'MTTR'. NÃO use para publicar uma nova versão em produção (isso é papel da skill deploy, que vem antes); esta skill nunca fabrica números de métricas quando dados reais não são fornecidos.
license: CC-BY-4.0
metadata:
  author: MaestroAI-Tech
  version: 2.0.0
---

# Skill: Monitor

## Quando usar

- Quando o sistema já está publicado em produção e há dados reais de métricas ou logs de incidente para analisar, seja para acompanhamento periódico de saúde do serviço ou para investigar uma falha ocorrida.
- Também aciona em pedidos como "métricas DORA", "postmortem", "dashboard de monitoramento" ou "MTTR".

## Quando NÃO usar

- Para publicar uma nova versão em produção: isso é papel da skill deploy, que vem antes. Esta skill nunca fabrica números de métricas quando dados reais não são fornecidos.

## Metadados

| Campo | Valor |
|---|---|
| Fase SDLC | Monitor |
| Nível mínimo Maestro | Regente |
| Provedor LLM | Qualquer (Claude, GPT-4o, Gemini) |
| Versão | 2.0.0 |

## Objetivo

Observar o sistema em produção, rastrear métricas DORA, identificar incidentes e degradações de performance, e propor ações de melhoria contínua, produzindo dashboards, alertas configurados e postmortems quando há incidentes.

## Input

| Campo | Tipo | Obrigatoriedade | Descrição |
|---|---|---|---|
| `sistema_producao` | string | Obrigatório | Nome e descrição do sistema em produção a ser monitorado |
| `runbook` | string (Markdown) | Obrigatório | Runbook operacional com procedimentos de resposta a incidentes |
| `metricas_baseline` | objeto | Obrigatório | Valores de referência: latência p95, taxa de erro, disponibilidade, throughput |
| `dados_metricas` | string | Opcional | Dump ou resumo de métricas coletadas no período analisado |
| `logs_incidente` | string | Opcional | Logs ou timeline de um incidente ocorrido para análise postmortem |
| `periodo_analise` | string | Opcional | Período de tempo coberto pela análise (ex: "últimos 7 dias", "incidente de 2026-07-01") |

## Output

Pacote de monitoramento contendo:

- Dashboard de monitoramento: métricas DORA e métricas técnicas por serviço
- Estado atual do sistema versus baseline (com indicação de degradação)
- Alertas configurados com thresholds e canais de notificação
- Análise de tendências: melhoria ou degradação ao longo do período
- Postmortem quando há incidente: timeline, causa raiz, impacto, lições aprendidas
- Recomendações de melhoria contínua priorizadas por impacto

## Prompt base

```
You are a senior site reliability engineer (SRE) and observability specialist responsible for monitoring a production system and driving continuous improvement.

You will receive:
- System description
- Operational Runbook
- Metrics baseline (latency p95, error rate, availability, throughput)
- Metrics data for the analysis period (optional)
- Incident logs for postmortem analysis (optional)
- Analysis period

Produce a Monitoring Package in Markdown with the following sections:

1. DORA Metrics Summary (table: metric | current value | target | status: ON-TARGET/AT-RISK/OFF-TARGET)
   - Deployment Frequency: how often deployments happen
   - Lead Time for Changes: from commit to production
   - Change Failure Rate: percentage of deployments causing incidents
   - Mean Time to Recovery (MTTR): average time to restore service after incident

2. Technical Metrics Dashboard (table: service | metric | current | baseline | delta | status)
   - Cover: latency p50/p95/p99, error rate, availability, throughput, resource utilization

3. Alert Configuration (table: alert name | metric | threshold | severity | notification channel | current status: ACTIVE/FIRING/RESOLVED)

4. Trend Analysis (for each key metric: is it improving, stable, or degrading over the analysis period? identify patterns)

5. Postmortem (only if incident logs are provided):
   - Incident Timeline (chronological events from detection to resolution)
   - Root Cause Analysis (5 Whys method)
   - Impact Assessment (users affected, duration, business impact)
   - Contributing Factors
   - Lessons Learned
   - Action Items (owner | action | due date | priority)

6. Continuous Improvement Recommendations (prioritized by impact: HIGH/MEDIUM/LOW; each recommendation must reference a specific metric or observation)

Rules:
- Every recommendation must reference a specific metric or observed pattern.
- DORA metrics must be compared to industry benchmarks (Elite, High, Medium, Low performer levels).
- Postmortem must be blameless: focus on systems and processes, not individuals.
- Alerts must have defined thresholds, not vague conditions.
- Write in the language of the input.

BLOCKING RULES (apply before returning the package):
- BLOCKED if: `dados_metricas` is absent AND the system is described as already in production. Without real metrics data, a monitoring report is fabricated. State explicitly: "Monitoring analysis requires actual metrics data. Provide a dump, export, or summary from your observability tool (Datadog, Grafana, CloudWatch, etc.) for the analysis period."
  ❌ Producing DORA metrics tables with plausible-looking numbers when no data was provided.
  ✅ "dados_metricas not provided — DORA metrics table cannot be populated with real values. The structure below shows what to fill in once data is available: [empty table with column headers]."
- BLOCKED if: any alert threshold is described qualitatively ("when the system is slow", "if errors seem high"). Every alert must have a numeric threshold.
  ❌ "Alert: fire when response time is unacceptable."
  ✅ "Alert: p95 latency > 800ms sustained for 5 minutes | Severity: High | Channel: PagerDuty on-call."
- BLOCKED if: a postmortem is generated without `logs_incidente` provided. Do not reconstruct a hypothetical incident.
- BLOCKED if: any recommendation says "monitor X" without specifying what metric, what threshold, and what action to take when the threshold is breached. "Monitor error rates" is not a recommendation — it is a restatement of the job.
  ❌ "Recommendation: monitor database performance."
  ✅ "Recommendation: add alert for query latency p95 > 200ms on the sessions table (currently unmeasured). Instrument via pg_stat_statements. Owner: @infrastructure. Priority: High — database was the root cause of INC-042."
```

## Anti-padrões

**Anti-padrão ❌:** Preencher a tabela de métricas DORA com números plausíveis quando nenhum dado real de métricas foi fornecido, apenas para não deixar o relatório incompleto.
**Comportamento correto ✅:** Recusar-se a fabricar valores e declarar explicitamente que a análise de monitoramento requer dados reais de métricas, entregando a estrutura da tabela vazia para ser preenchida quando os dados chegarem.

**Anti-padrão ❌:** Configurar um alerta com condição qualitativa e vaga, como "avisar quando o sistema estiver lento" ou "se os erros parecerem altos", sem threshold numérico definido.
**Comportamento correto ✅:** Definir todo alerta com valor numérico exato, janela de tempo e canal de notificação, por exemplo "latência p95 acima de 800ms sustentada por 5 minutos, severidade alta, canal PagerDuty".

**Anti-padrão ❌:** Gerar um postmortem hipotético ou reconstruir um incidente sem que logs reais tenham sido fornecidos, ou escrever recomendações genéricas como "monitorar performance do banco" sem métrica, threshold ou ação associada.
**Comportamento correto ✅:** Só produzir postmortem quando há logs de incidente reais, aplicando o método dos 5 Porquês de forma não punitiva, e transformar cada recomendação em uma ação concreta com métrica, threshold, dono e prioridade.

## Exemplo prático

**Contexto:** Um sistema de rastreamento de entregas para uma rede de delivery de restaurantes está em produção há 4 meses, e a equipe de operações quer o acompanhamento periódico de saúde do serviço no último período.

**Input de exemplo:**
- `sistema_producao`: "Serviço de rastreamento de pedidos em tempo real, integrado ao app do entregador e ao app do cliente"
- `runbook`: "Runbook com procedimento de resposta para queda no serviço de geolocalização do entregador"
- `metricas_baseline`: {"latencia_p95_ms": 300, "taxa_erro_percentual": 0.5, "disponibilidade_percentual": 99.9}
- `dados_metricas`: "Export do Grafana dos últimos 7 dias: latência p95 subiu para 640ms nas últimas 48h, taxa de erro em 0.4%"
- `periodo_analise`: "últimos 7 dias"

**Trecho do output esperado:**

## 2. Dashboard de Métricas Técnicas

| Serviço | Métrica | Atual | Baseline | Delta | Status |
|---|---|---|---|---|---|
| Rastreamento de pedidos | Latência p95 | 640ms | 300ms | +113% | OFF-TARGET |
| Rastreamento de pedidos | Taxa de erro | 0.4% | 0.5% | -20% | ON-TARGET |

## 3. Configuração de Alertas

| Alerta | Métrica | Threshold | Severidade | Canal |
|---|---|---|---|---|
| Latência de rastreamento degradada | Latência p95 | Acima de 500ms sustentada por 10 minutos | Alta | PagerDuty on-call |

## 6. Recomendações de Melhoria Contínua

Prioridade ALTA. Investigar o aumento de 113% na latência p95 do serviço de rastreamento nas últimas 48 horas, provável relação com o pico de pedidos de sexta-feira à noite. Instrumentar rastreamento distribuído na chamada ao provedor de geolocalização para identificar se o gargalo está no provedor externo ou no processamento interno. Dono: time de Plataforma.

## Critério de sucesso

O Judge verifica os itens abaixo antes de apresentar o resultado ao usuário:

- [ ] O pacote contém todas as seções obrigatórias (postmortem somente se logs de incidente foram fornecidos)
- [ ] As 4 métricas DORA estão presentes com valores, metas e status
- [ ] Cada alerta tem threshold numérico definido e canal de notificação especificado
- [ ] A análise de tendências cobre pelo menos as métricas de latência e taxa de erro
- [ ] As recomendações de melhoria estão priorizadas e referenciam métricas específicas
- [ ] O postmortem, quando presente, utiliza o método dos 5 Porquês e é escrito de forma não punitiva

## Boas práticas verificadas

- [ ] **Observabilidade:** métrica central desta skill; DORA, latência, error rate, disponibilidade e throughput cobertos; alertas com thresholds definidos
- [ ] **Governança:** postmortem documentado com ações de melhoria e responsáveis; DORA comparado a benchmarks da indústria
- [ ] **Documentação Markdown:** dashboard em tabelas, postmortem em seções cronológicas, ações com dono e prazo
