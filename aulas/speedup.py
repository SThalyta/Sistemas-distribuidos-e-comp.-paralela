import time
import math
from concurrent.futures import ProcessPoolExecutor

# Uma tarefa que consome um tempo razoável de CPU
def tarefa_pesada(numero):
    """
    Realiza um cálculo matematicamente 'pesado' apenas para gastar tempo de CPU.
    """
    resultado = 0
    for i in range(10000):
        resultado += math.sin(numero) * math.cos(numero) * math.tan(numero)
    return resultado

def versao_sequencial(dados):
    """
    Executa a tarefa pesada em uma lista de dados, um por um.
    """
    print("Iniciando a versão SEQUENCIAL...")
    resultados = []
    for item in dados:
        resultados.append(tarefa_pesada(item))
    return resultados

def versao_paralela(dados, num_processos):
    """
    Executa a tarefa pesada em paralelo, dividindo os dados entre vários processos.
    """
    print(f"Iniciando a versão PARALELA com {num_processos} processos...")
    
    # O ProcessPoolExecutor gerencia um "exército" de processos para nós.
    with ProcessPoolExecutor(max_workers=num_processos) as executor:
        # A função 'map' aplica 'tarefa_pesada' a cada item da lista 'dados' em paralelo.
        resultados = list(executor.map(tarefa_pesada, dados))
    return resultados

if __name__ == '__main__':
    # Preparando um grande volume de dados para processar
    volume_de_dados = list(range(2000))
    numero_de_processadores = 4 # Mude aqui para o número de núcleos do seu PC

    # --- Medindo o tempo da versão sequencial ---
    inicio_seq = time.perf_counter()
    versao_sequencial(volume_de_dados)
    fim_seq = time.perf_counter()
    tempo_sequencial = fim_seq - inicio_seq
    print(f"Tempo da versão sequencial: {tempo_sequencial:.4f} segundos\n")

    # --- Medindo o tempo da versão paralela ---
    inicio_par = time.perf_counter()
    versao_paralela(volume_de_dados, numero_de_processadores)
    fim_par = time.perf_counter()
    tempo_paralelo = fim_par - inicio_par
    print(f"Tempo da versão paralela: {tempo_paralelo:.4f} segundos\n")
    
    # --- Calculando o Speedup ---
    if tempo_paralelo > 0:
        speedup = tempo_sequencial / tempo_paralelo
        print(f"📊 O Speedup obtido foi de: {speedup:.2f}x")
    else:
        print("Não foi possível calcular o speedup (divisão por zero).")