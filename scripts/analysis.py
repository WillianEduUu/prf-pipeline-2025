import pandas as pd
import numpy as np

df = pd.read_csv(
    "data/dados_brutos/base_prf.csv",
    sep=";",
    encoding="latin1"
)
print(df.groupby("id").size().describe())
print(df.groupby("id").size().sort_values(ascending=False).head(20))
print(df.shape)
print(df["id"].nunique())
print(df["pesid"].nunique())
print(df.groupby("pesid").size().describe())
print(df.groupby("pesid").size().sort_values(ascending=False).head(20))
print(df[df["id"] == 653691].head(20))
print(df[df["pesid"] == 123456].head(20))
print(df[["id", "pesid", "id_veiculo"]].duplicated().sum())
print(df[["id", "pesid", "id_veiculo"]].drop_duplicates().shape)
print(
    df[
        ["id", "pesid", "id_veiculo"]
    ]
    .duplicated(keep=False)
    .sum()
)
duplicatas = df[
    df[["id","pesid","id_veiculo"]]
    .duplicated(keep=False)
]
print(
    duplicatas
    .sort_values(["id","pesid","id_veiculo"])
    .head(20)
)
duplicadas = df.duplicated()
print("Linhas duplicadas:", duplicadas.sum())