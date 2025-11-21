import threading
import time
import random

NUM_FILOSOFOS = 5
TEMPO_PENSAR_MIN = 1
TEMPO_PENSAR_MAX = 3
TEMPO_COMER_MIN = 1
TEMPO_COMER_MAX = 2

class Filosofo(threading.Thread):
    def __init__(self, index, hashi_esquerda, hashi_direita):
        super().__init__()
        self.index = index
        self.hashi_esquerda = hashi_esquerda
        self.hashi_direita = hashi_direita
        self.running = True

    def run(self):
        while self.running:
            self.pensar()
            self.comer()

    def pensar(self):
        print(f"Filósofo {self.index} está PENSANDO.")
        time.sleep(random.uniform(TEMPO_PENSAR_MIN, TEMPO_PENSAR_MAX))

    def comer(self):
        print(f"Filósofo {self.index} está COM FOME.")
        
        primeiro_hashi = self.hashi_esquerda
        segundo_hashi = self.hashi_direita

        if self.index % 2 != 0:
            primeiro_hashi = self.hashi_direita
            segundo_hashi = self.hashi_esquerda

        with primeiro_hashi:
            with segundo_hashi:
                print(f"Filósofo {self.index} pegou os dois hashis e está COMENDO.")
                time.sleep(random.uniform(TEMPO_COMER_MIN, TEMPO_COMER_MAX))
                print(f"Filósofo {self.index} terminou de comer e soltou os hashis.")

def main():
    hashis = [threading.Lock() for _ in range(NUM_FILOSOFOS)]
    filosofos = []

    print("--- Jantar dos Filósofos Iniciado ---")

    for i in range(NUM_FILOSOFOS):
        hashi_dir = hashis[i]
        hashi_esq = hashis[(i + 1) % NUM_FILOSOFOS]
        
        f = Filosofo(i, hashi_esq, hashi_dir)
        filosofos.append(f)
        f.start()

    try:
        while True:
            time.sleep(0.1)
    except KeyboardInterrupt:
        print("\nEncerrando o jantar...")
        for f in filosofos:
            f.running = False

if __name__ == "__main__":
    main()
