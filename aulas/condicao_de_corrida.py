# arquivo: condicao_de_corrida.py
import numpy as np
import multiprocessing as mp
from multiprocessing import shared_memory

def incrementador(nome_memoria, shape, dtype, iteracoes):
    """Processo que incrementa a matriz N vezes."""
    memoria_existente = shared_memory.SharedMemory(name=nome_memoria)
    matriz = np.ndarray(shape, dtype=dtype, buffer=memoria_existente.buf)

    for _ in range(iteracoes):
        matriz += 1 # Operação de incremento

    memoria_existente.close()

if __name__ == "__main__":
    shape = (2, 2)
    dtype = np.int32
    iteracoes_por_processo = 100000

    matriz_base = np.zeros(shape, dtype=dtype)

    memoria_comp = shared_memory.SharedMemory(create=True, size=matriz_base.nbytes)
    matriz_compartilhada = np.ndarray(shape, dtype=dtype, buffer=memoria_comp.buf)
    matriz_compartilhada[:] = matriz_base[:]

    print(f"Matriz inicial:\n{matriz_compartilhada}")
    print(f"Dois processos irão incrementar a matriz {iteracoes_por_processo} vezes cada.")
    print(f"Valor esperado ao final: {iteracoes_por_processo * 2}")

    p1 = mp.Process(target=incrementador, args=(memoria_comp.name, shape, dtype, iteracoes_por_processo))
    p2 = mp.Process(target=incrementador, args=(memoria_comp.name, shape, dtype, iteracoes_por_processo))

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print(f"\nMatriz final (sem sincronização):\n{matriz_compartilhada}")

    memoria_comp.close()
    memoria_comp.unlink()