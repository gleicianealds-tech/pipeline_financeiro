import pandas as pd
import random
from datetime import datetime, timedelta
# Garantir resultados reproduzíveis
random.seed(42)
# Dados da empresa fictícia
empresas = ["Grupo Empresarial Alfa"]
filiais = ["Matriz", "Filial Norte", "Filial Sul"]
tipos = ["Receita", "Despesa"]
fornecedores = [
    "Fornecedor A",
    "Fornecedor B",
    "Fornecedor C",
    "Fornecedor D",
    "Fornecedor E"
]
clientes = [
    "Cliente A",
    "Cliente B",
    "Cliente C",
    "Cliente D",
    "Cliente E"
]
naturezas = [
    "Vendas",
    "Serviços",
    "Salários",
    "Aluguel",
    "Energia",
    "Materiais",
    "Impostos",
    "Transporte"
]
status = ["Pago", "Pendente", "Cancelado"]
# Gerar 12.000 movimentações financeiras
dados = []
data_inicial = datetime(2026, 1, 1)
for i in range(12000):

    tipo = random.choice(tipos)

    movimentacao = {
        "id": i + 1,
        "data": data_inicial + timedelta(
            days=random.randint(0, 340)
        ),
        "empresa": random.choice(empresas),
        "filial": random.choice(filiais),
        "tipo": tipo,
        "fornecedor": random.choice(fornecedores)
        if tipo == "Despesa" else None,
        "cliente": random.choice(clientes)
        if tipo == "Receita" else None,
        "natureza": random.choice(naturezas),
        "valor": round(random.uniform(100, 15000), 2),
        "status": random.choice(status)
    }
    dados.append(movimentacao)
# Criar DataFrame
df = pd.DataFrame(dados)
# Salvar arquivo CSV
df.to_csv(
    "data/input.csv",
    index=False,
    encoding="utf-8-sig"
)
print("Base financeira criada com sucesso!")
print(f"Total de registros: {len(df)}")
print(df.head())