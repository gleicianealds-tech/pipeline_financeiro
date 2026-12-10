import pandas as pd

def transformar_dados(df):
    """
    Prepara e organiza os dados financeiros.
    """

    print("Iniciando transformação dos dados...")

    # Converter a coluna data
    df["data"] = pd.to_datetime(df["data"])

    # Remover registros duplicados
    df = df.drop_duplicates(subset=["id"])

    # Remover registros sem valor
    df = df.dropna(subset=["valor"])

    # Garantir valores numéricos
    df["valor"] = pd.to_numeric(df["valor"])

    print(f"Transformação concluída: {len(df)} registros.")

    return df
