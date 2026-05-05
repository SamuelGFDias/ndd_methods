import inspect
import time
import functools


def medir_tempo(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
    # Verifica se a função é assíncrona
        if inspect.iscoroutinefunction(func):
            async def async_wrapper():
                start = time.perf_counter()
                try:
                    result = await func(*args, **kwargs)
                    return result
                finally:
                    end = time.perf_counter()
                    print(f"⏱️ (Async) {func.__name__}: {end - start:.4f}s")
            return async_wrapper()
        else:
            # Lógica para funções síncronas
            start = time.perf_counter()
            try:
                result = func(*args, **kwargs)
                return result
            finally:
                end = time.perf_counter()
                print(f"⏱️ (Sync) {func.__name__}: {end - start:.4f}s")
    
    return wrapper