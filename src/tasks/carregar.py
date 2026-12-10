import os

def carregar_dados(df, caminho):
    """
    Salva os dados financeiros transformados em CSV.
    """

    print("Iniciando carga dos dados...")

    # Criar a pasta de destino, se necessário
    os.makedirs(os.path.dirname(caminho), exist_ok=True)

    # Salvar os dados tratados
    df.to_csv(
        caminho,
        index=False,
        encoding="utf-8-sig"
    )

    print(f"Carga concluída: {len(df)} registros salvos.")