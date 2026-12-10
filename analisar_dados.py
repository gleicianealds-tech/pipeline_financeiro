import pandas as pd

# Ler a base financeira
df = pd.read_csv("data/input.csv")

# Mostrar as primeiras movimentações
print("BASE FINANCEIRA")
print(df.head())

# Verificar quantidade de registros
print("\nTOTAL DE REGISTROS:")
print(len(df))

# Verificar informações das colunas
print("\nINFORMAÇÕES DA BASE:")
print(df.info())