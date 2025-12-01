import random

class Territorio:
    def __init__(self, nome, continente):
        self.nome = nome
        self.continente = continente
        self.dono = None
        self.exercitos = 1
        self.vizinhos = []

class Jogador:
    def __init__(self, nome):
        self.nome = nome
        self.territorios = []

class Jogo:
    def __init__(self):
        self.jogadores = []
        self.territorios = []
        self.turno = 0

    def adicionar_jogador(self, nome):
        self.jogadores.append(Jogador(nome))

    def distribuir_territorios(self):
        random.shuffle(self.territorios)
        for i, t in enumerate(self.territorios):
            j = self.jogadores[i % len(self.jogadores)]
            t.dono = j
            j.territorios.append(t)
