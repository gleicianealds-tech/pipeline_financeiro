from task import ExtrairTask, TransformarTask, CarregarTask
from utils.logger import configurar_logger
from utils.decorators import medir_tempo


class Pipeline:

    def __init__(self, extrair, transformar, carregar, logger):
        self.extrair = extrair
        self.transformar = transformar
        self.carregar = carregar
        self.logger = logger

    @medir_tempo("Extrair")
    def executar_extracao(self):
        return self.extrair.executar()

    @medir_tempo("Transformar")
    def executar_transformacao(self, df):
        return self.transformar.executar(df)

    @medir_tempo("Carregar")
    def executar_carga(self, df):
        return self.carregar.executar(df)

    def executar(self):

        try:
            print("================================")
            print("INICIANDO PIPELINE FINANCEIRO")
            print("================================")

            self.logger.info("Iniciando pipeline financeiro")

            print("\nExecutando tarefa: Extrair")
            df = self.executar_extracao()
            print("Tarefa Extrair finalizada com sucesso.")

            print("\nExecutando tarefa: Transformar")
            df = self.executar_transformacao(df)

            df.to_csv(
                "data/stage.csv",
                index=False,
                encoding="utf-8-sig"
            )

            print("Arquivo stage.csv gerado com sucesso.")
            print("Tarefa Transformar finalizada com sucesso.")

            print("\nExecutando tarefa: Carregar")
            self.executar_carga(df)
            print("Tarefa Carregar finalizada com sucesso.")

            print("\nPIPELINE EXECUTADO COM SUCESSO!")

            self.logger.info("Pipeline finalizado com sucesso")

        except Exception:
            self.logger.exception("Erro durante a execução do pipeline")
            raise


def executar_pipeline():

    logger = configurar_logger()

    extrair = ExtrairTask("data/input.csv")
    transformar = TransformarTask()
    carregar = CarregarTask("data/output.csv")

    pipeline = Pipeline(
        extrair,
        transformar,
        carregar,
        logger
    )

    pipeline.executar()