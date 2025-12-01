from models import Jogo, Territorio

def main():
    jogo = Jogo()
    jogo.adicionar_jogador("Jogador 1")
    jogo.adicionar_jogador("Jogador 2")

    # Criando territórios simples
    t1 = Territorio("Brasil", "América do Sul")
    t2 = Territorio("Argentina", "América do Sul")
    t1.vizinhos.append(t2)
    t2.vizinhos.append(t1)

    jogo.territorios.extend([t1, t2])
    jogo.distribuir_territorios()

    print("Jogo iniciado com 2 territórios e 2 jogadores.")

if __name__ == "__main__":
    main()
