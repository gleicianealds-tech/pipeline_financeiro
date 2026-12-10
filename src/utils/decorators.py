import time
from functools import wraps


def medir_tempo(nome_tarefa):

    def decorator(func):

        @wraps(func)
        def wrapper(self, *args, **kwargs):

            inicio = time.perf_counter()

            try:
                resultado = func(self, *args, **kwargs)

                duracao = time.perf_counter() - inicio

                self.logger.info(
                    f"{nome_tarefa}: OK - {duracao:.3f}s"
                )

                return resultado

            except Exception:
                duracao = time.perf_counter() - inicio

                self.logger.exception(
                    f"{nome_tarefa}: ERRO - {duracao:.3f}s"
                )

                raise

        return wrapper

    return decorator
