from pathlib import Path
import zipfile
import gdown

FILE_ID = "1-Gp9S-ALO0D1nT8S_OKoC8xlW7BY8F82"
URL = f"https://drive.google.com/uc?id={FILE_ID}"
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "dados_brutos"
ZIP_PATH = RAW_DIR / "acidentes_prf.zip"
CSV_NAME = "base_prf.csv"
RAW_DIR.mkdir(parents=True, exist_ok=True)
print("Baixando base da PRF...")

gdown.download(
    URL,
    str(ZIP_PATH),
    quiet=False
)
print("Download concluído!")
print("Extraindo arquivos...")

for file in RAW_DIR.iterdir():
    if file.is_file() and file.suffix != ".zip":
        file.unlink()
with zipfile.ZipFile(ZIP_PATH, "r") as zip_ref:
    zip_ref.extractall(RAW_DIR)
print("Extração concluída!")

csv_files = list(RAW_DIR.glob("*.csv"))

if len(csv_files) != 1:
    raise RuntimeError(
        f"Esperado exatamente 1 arquivo CSV, mas foram encontrados {len(csv_files)}."
    )

csv_files[0].rename(RAW_DIR / CSV_NAME)
print(f"Arquivo renomeado para: {CSV_NAME}")

ZIP_PATH.unlink(missing_ok=True)
print("Arquivo ZIP removido.")
print("Base pronta em:")
print(RAW_DIR / CSV_NAME)