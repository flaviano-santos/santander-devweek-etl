from pathlib import Path
import pandas as pd

from message_generator import generate_message


BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_PATH = BASE_DIR / "data" / "input" / "users.csv"
OUTPUT_PATH = BASE_DIR / "data" / "output" / "users_with_messages.csv"


def extract(path: Path) -> pd.DataFrame:
    """
    Extrai os dados do CSV.
    """
    if not path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {path}")

    return pd.read_csv(path)


def transform(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpa dados básicos e gera mensagens personalizadas.
    """
    required_columns = {"id", "nome", "conta", "cartao"}
    missing = required_columns - set(df.columns)

    if missing:
        raise ValueError(f"Colunas obrigatórias ausentes: {missing}")

    df = df.copy()

    # limpeza simples
    df["nome"] = df["nome"].fillna("").astype(str).str.strip()
    df.loc[df["nome"] == "", "nome"] = None

    # geração da mensagem
    df["mensagem"] = df.apply(
        lambda row: generate_message(row["nome"], row["conta"]),
        axis=1
    )

    return df


def load(df: pd.DataFrame, path: Path) -> None:
    """
    Salva o resultado final em CSV.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)


def main():
    df_raw = extract(INPUT_PATH)
    df_processed = transform(df_raw)
    load(df_processed, OUTPUT_PATH)

    print("ETL finalizado com sucesso.")
    print(f"Arquivo gerado em: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
