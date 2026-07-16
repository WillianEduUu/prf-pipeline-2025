import pandas as pd
import numpy as np

df = pd.read_csv(
    "data/dados_brutos/base_prf.csv",
    sep=";",
    encoding="latin1"
)
df = df.drop_duplicates()
df["data_inversa"] = pd.to_datetime(
    df["data_inversa"],
    dayfirst=True,
    errors="coerce"
)
df["ano"] = df["data_inversa"].dt.year
df["mes"] = df["data_inversa"].dt.month
df["dia"] = df["data_inversa"].dt.day
meses = {
    1: "Janeiro",
    2: "Fevereiro",
    3: "Março",
    4: "Abril",
    5: "Maio",
    6: "Junho",
    7: "Julho",
    8: "Agosto",
    9: "Setembro",
    10: "Outubro",
    11: "Novembro",
    12: "Dezembro"
}
df["nome_mes"] = df["mes"].map(meses)
df["ano_mes"] = df["data_inversa"].dt.strftime("%Y-%m")

df["hora"] = pd.to_datetime(
    df["horario"],
    format="%H:%M:%S",
    errors="coerce"
).dt.hour

def periodo(h):
    if pd.isna(h):
        return np.nan
    elif 0 <= h < 6:
        return "Madrugada"
    elif 6 <= h < 12:
        return "Manhã"
    elif 12 <= h < 18:
        return "Tarde"
    else:
        return "Noite"
df["periodo_dia"] = df["hora"].apply(periodo)

df["idade"] = pd.to_numeric(
    df["idade"],
    errors="coerce"
)
bins = [0, 17, 29, 44, 59, 150]
labels = [
    "0-17",
    "18-29",
    "30-44",
    "45-59",
    "60+"
]
df["pesid"] = df["pesid"].replace(0, np.nan)
df["faixa_etaria"] = pd.cut(
    df["idade"],
    bins=bins,
    labels=labels
)
mapa = {
    "Sem Vítimas": "Sem vítima",
    "Com Vítimas Feridas": "Com vítima ferida",
    "Com Vítimas Fatais": "Com vítima fatal"
}
df["severidade"] = df["classificacao_acidente"].map(mapa)
df["latitude"] = pd.to_numeric(
    df["latitude"].astype(str).str.replace(",", "."),
    errors="coerce"
)
df["longitude"] = pd.to_numeric(
    df["longitude"].astype(str).str.replace(",", "."),
    errors="coerce"
)
df["br"] = pd.to_numeric(
    df["br"],
    errors="coerce"
).astype("Int64")
df["km"] = pd.to_numeric(
    df["km"].astype(str).str.replace(",", "."),
    errors="coerce"
)
ordem = {
    "segunda-feira": 1,
    "terça-feira": 2,
    "quarta-feira": 3,
    "quinta-feira": 4,
    "sexta-feira": 5,
    "sábado": 6,
    "domingo": 7
}
df["ordem_dia_semana"] = df["dia_semana"].map(ordem)
trocas = [
    "Não Informado",
    "Ignorado"
]
for coluna in [
    "sexo",
    "tipo_veiculo",
    "tipo_envolvido"
]:
    df[coluna] = df[coluna].replace(trocas, np.nan)
df["acidente_unico"] = (
    ~df.duplicated(subset="id")
).astype(int)
df.to_csv(
    "data/dados_processados/acidentes_tratados.csv",
    index=False,
    encoding="utf-8-sig"
)
print("Base tratada criada com sucesso!")