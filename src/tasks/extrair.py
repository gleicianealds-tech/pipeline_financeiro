import pandas as pd

def extrair_dados(caminho):
    """
    Extrai os dados financeiros de um arquivo CSV.
    """
    print("Iniciando extração dos dados...")

    df = pd.read_csv(caminho)

    print(f"Extração concluída: {len(df)} registros encontrados.")

    return df