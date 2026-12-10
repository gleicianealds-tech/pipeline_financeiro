import logging
import os

def configurar_logger():
    # Criar a pasta de logs, se necessário
    os.makedirs("logs", exist_ok=True)

    logging.basicConfig(
        filename="logs/execucao.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        encoding="utf-8"
    )

    return logging.getLogger("pipeline_financeiro")