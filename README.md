# Acidentes PRF 2025 — Dashboard e Pipeline de Dados

Projeto de análise de acidentes de trânsito registrados pela Polícia Rodoviária Federal (PRF) em 2025. Inclui pipeline de download e tratamento de dados em Python, além de um dashboard interativo em Power BI.

---

## 📁 Estrutura do Projeto

```
├── Dashboard/
│   ├── acidentes_prf_2025.pbix     # Dashboard Power BI
|   ├── acidentes_prf_2025.pdf      # Export estático do dashboard
│   └── indicadores.md               # Descrição de todas as métricas do dashboard
|
├── data/
│   ├── dados_brutos/          # CSV bruto baixado da PRF (não versionado)
│   ├── dados_processados/     # CSV tratado, pronto para uso no dashboard
│   └── refs/                  # Base auxiliar de população por UF (IBGE)
│       ├── estimativa_dou_2024.pdf
│       ├── populacao_uf_brasil.csv
│       └── README.md
│
|── scripts/
|    ├── analysis.py            # Exploração da base (duplicatas, granularidade)
|    ├── download.py            # Baixa e extrai a base bruta da PRF
|    └── treat.py                # Tratamento e geração da base final
|
├── .gitattributes              # Define arquivos rastreados via Git LFS (.csv, .pbix)
├── README.md
└── requirements.txt
```

---

## 📊 Sobre os Dados

- **Fonte**: Polícia Rodoviária Federal (PRF) — dados abertos de acidentes rodoviários, ano de referência 2025.
- **Base auxiliar**: estimativa populacional por UF (IBGE, 2024), usada para calcular a métrica de risco relativo (envolvidos por 100 mil habitantes). Detalhes em [`data/refs/README.md`](data/refs/README.md).
- A base bruta **não está incluída neste repositório** por questão de tamanho de arquivo. Use o script `download.py` para obtê-la automaticamente.

---

## ⚙️ Scripts

### `scripts/download.py`
Baixa o arquivo compactado da base da PRF (hospedado no Google Drive), extrai o CSV e padroniza o nome do arquivo em `data/dados_brutos/base_prf.csv`.

### `scripts/analysis.py`
Script de exploração usado durante o desenvolvimento para entender a granularidade da base (ex: verificar se a chave é por acidente, por pessoa ou por veículo, identificar duplicatas). Não gera nenhum arquivo de saída — é só para investigação.

### `scripts/treat.py`
Faz o tratamento completo da base e gera o arquivo final em `data/dados_processados/acidentes_tratados.csv`. Principais transformações:

- Conversão de datas e criação de colunas derivadas (`ano`, `mes`, `dia`, `nome_mes`, `ano_mes`)
- Extração de hora e classificação em período do dia (Madrugada, Manhã, Tarde, Noite)
- Criação de faixas etárias (0-17, 18-29, 30-44, 45-59, 60+)
- Padronização de severidade do acidente (Sem vítima, Com vítima ferida, Com vítima fatal)
- Tratamento de coordenadas geográficas e da coluna `km`
- Ordenação lógica dos dias da semana (`ordem_dia_semana`)
- Padronização de valores "Não Informado"/"Ignorado" como nulos em colunas categóricas
- Criação da flag `acidente_unico`, usada para deduplicar acidentes em métricas onde a granularidade da base (por pessoa envolvida) inflaria a contagem

---

## ▶️ Como Rodar

1. Clone o repositório
2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Baixe a base bruta:
   ```bash
   python scripts/download.py
   ```
4. Trate os dados:
   ```bash
   python scripts/treat.py
   ```
5. Abra `Dashboard/acidentes_prf_2025.pbix` no **Power BI Desktop** (Windows) e atualize a fonte de dados apontando para `data/dados_processados/acidentes_tratados.csv`, caso o caminho local seja diferente.

> O Power BI Desktop está disponível gratuitamente apenas para Windows. Para visualizar o dashboard sem instalar o programa, consulte o PDF em `Dashboard/acidentes_prf_2025.pdf`.

> ⚠️ **Sobre o arquivo `.pbix`**: os dados já vêm carregados dentro do arquivo (modo Import), então ele abre e funciona normalmente em qualquer máquina, sem precisar do CSV local. A única exceção é se você clicar em **Atualizar (Refresh)** dentro do Power BI Desktop — nesse caso, ele vai tentar reler o CSV a partir do caminho original configurado na máquina de origem, e vai dar erro. Para atualizar com dados novos, rode o pipeline (`scripts/download.py` + `scripts/treat.py`) e reconecte a fonte em **Transformar Dados → Configurações da fonte de dados**, apontando para o caminho local do seu `data/dados_processados/acidentes_tratados.csv`.

---

## 📈 Dashboard

O dashboard possui duas páginas, navegáveis pelas abas na parte inferior do Power BI Desktop:

1. **Overview** — indicadores gerais (total de acidentes, envolvidos, óbitos, taxa de mortalidade, distribuição temporal e geográfica)
2. **Detalhamento** — causas, perfil das vítimas, condição meteorológica e padrões por dia/horário

A descrição completa de cada métrica está em [`indicadores.md`](indicadores.md).

---

## 🗒️ Notas Metodológicas

- A base tem granularidade por **pessoa envolvida** (`pesid`), não por acidente. Métricas de contagem de acidentes usam a flag `acidente_unico` para evitar duplicação; métricas sobre pessoas usam contagem direta.
- A taxa de mortalidade é calculada como óbitos ÷ total de acidentes (não óbitos ÷ envolvidos).
