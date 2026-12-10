from abc import ABC, abstractmethod

from tasks.extrair import extrair_dados
from tasks.transformar import transformar_dados
from tasks.carregar import carregar_dados


class Task(ABC):

    @abstractmethod
    def executar(self, *args, **kwargs):
        pass


class ExtrairTask(Task):

    def __init__(self, caminho):
        self.caminho = caminho

    def executar(self):
        return extrair_dados(self.caminho)


class TransformarTask(Task):

    def executar(self, df):
        return transformar_dados(df)


class CarregarTask(Task):

    def __init__(self, caminho):
        self.caminho = caminho

    def executar(self, df):
        carregar_dados(df, self.caminho)