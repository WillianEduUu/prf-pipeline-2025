# Indicadores do Dashboard — Acidentes PRF 2025

Este documento descreve todas as métricas e visualizações presentes nas duas páginas do dashboard.

---

## Página 1 — Overview

### Cards (KPIs principais)

| Indicador | Descrição |
|---|---|
| **Total de Acidentes** | Contagem de acidentes únicos registrados pela PRF em 2025 (deduplicado por ocorrência, não por pessoa envolvida). |
| **Envolvidos** | Número total de pessoas envolvidas nos acidentes (condutores, passageiros, pedestres etc.). |
| **Média Diária** | Média de acidentes por dia corrido do período, calculada com base no intervalo entre a primeira e a última data registrada. |
| **Óbitos** | Total de vítimas fatais registradas nos acidentes. |
| **Taxa de Mortalidade** | Percentual de óbitos em relação ao total de acidentes (óbitos ÷ total de acidentes). |

### Gráficos

| Visual | Descrição |
|---|---|
| **Distribuição Durante o Ano** | Evolução mensal da quantidade de acidentes ao longo de 2025. |
| **Principais Tipos de Acidente** | Participação percentual de cada tipo de acidente (colisão traseira, transversal, lateral mesmo sentido, saída de leito carroçável, tombamento, colisão com objeto). |
| **Risco Relativo por UF** | Ranking de estados por envolvidos a cada 100 mil habitantes, indicando risco relativo (não volume bruto). |
| **Quantidade de Acidentes por Unidade Federativa** | Mapa do Brasil com intensidade de acidentes por estado. |

### Filtros
UF · Mês · Período do Dia · Tipo de Veículo · Tipo de Pista · Faixa Etária

---

## Página 2 — Detalhamento

### Cards (KPIs complementares)

| Indicador | Descrição |
|---|---|
| **Ilesos** | Total de pessoas envolvidas que não sofreram nenhum ferimento. |
| **Feridos Leves** | Total de pessoas com ferimentos leves. |
| **Feridos Graves** | Total de pessoas com ferimentos graves. |
| **Acidentes Fatais (%)** | Percentual de acidentes classificados como "Com Vítimas Fatais" em relação ao total de acidentes. |
| **Taxa de Mortalidade** | Mesma métrica da página 1, repetida como referência cruzada. |

### Gráficos

| Visual | Descrição |
|---|---|
| **Top 10 Causas de Acidente** | Ranking das 10 causas mais frequentes (ex: ausência de reação do condutor, reação tardia, velocidade incompatível). |
| **Perfil dos Envolvidos por Faixa Etária e Sexo** | Quantidade de pessoas envolvidas, cruzando faixa etária (0-17, 18-29, 30-44, 45-59, 60+) com sexo (Feminino, Masculino, Não Informado). |
| **Distribuição de Acidentes por Condição Meteorológica** | Participação percentual das condições climáticas no momento do acidente (céu claro, nublado, chuva, sol, garoa/chuvisco). |
| **Mapa de Calor: Acidentes por Dia da Semana e Horário** | Matriz cruzando dia da semana (linhas) e hora do dia (colunas), com intensidade de cor indicando concentração de acidentes. |
| **Gravidade dos Acidentes** | Contagem de acidentes por classificação de severidade (com vítima ferida, sem vítima, com vítima fatal). |

### Filtros
UF · Mês · Causa do Acidente · Sexo · Condição Meteorológica

---

## Notas Metodológicas

- **Acidente vs. Envolvido**: a base de dados tem granularidade por pessoa envolvida (`pesid`). Métricas de acidente usam deduplicação (`acidente_unico`); métricas de pessoas usam contagem direta por linha.
- **Taxa de Mortalidade**: calculada como óbitos ÷ total de acidentes (não óbitos ÷ envolvidos).
- **Fonte dos dados**: Polícia Rodoviária Federal (PRF) — dados abertos, ano de referência 2025.
