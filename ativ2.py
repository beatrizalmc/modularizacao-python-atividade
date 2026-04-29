import random 

# CRIAR TABULEIRO
def criar_tabuleiro(n):
    tabuleiro = []

    for i in range(n):
        linha = []

        for j in range(n):
            linha.append('_')

        tabuleiro.append(linha)

    return tabuleiro

# PREENCHER ALEATORIAMENTE COM OS ELEMENTOS
def preencher_aleatorio(tabuleiro, n) :
    posicoes = []

    # 0,0 não pode ser nada
    while len(posicoes) < (n*n - 1):
        l = random.randint(0, n-1)
        c = random.randint(0, n-1)
        if (l, c) != (0, 0) and (l, c) not in posicoes:
            posicoes.append((l, c))

    # saida
    saida = posicoes.pop()
    tabuleiro[saida[0]][saida[1]] = 'S'

    # abismos
    qtd_abismos = random.randint(3, 6)
    for _ in range(qtd_abismos):
        l, c = posicoes.pop()
        tabuleiro[l][c] = 'A'

    # marcações
    qtd_marcacoes = random.randint(5, 8)
    for _ in range(qtd_marcacoes):
        l, c = posicoes.pop()
        tabuleiro[l][c] = 'M'

    return saida

# DAR DICA
def dar_dica(l, c, saida) :
    dica = ""

    if saida[0] > l:
        dica += "Baixo "
    elif saida[0] < l:
        dica += "Cima "

    if saida[1] > c:
        dica += "Direita"
    elif saida[1] < c:
        dica += "Esquerda"

    print("Dica: a saída está mais para -", dica)

# MOSTRAR MAPA
def mostrar_mapa(visivel) :
    print("\nMapa da Caverna:")
    for linha in visivel:
        print(' '.join(linha))

# JOGO
def jogar() :
    while True:
        print("----------------------------------------------------------------------------")
        print("Bem-vindo à Exploração da Caverna Perdida!")
        print("----------------------------------------------------------------------------")
        print("O objetivo do jogo é encontrar a saída da caverna!")
        print("----------------------------------------------------------------------------")
        print("VAMOS LÁ...")
        print("----------------------------------------------------------------------------")

        n = int(input("Digite o tamanho da caverna NxN (5 a 10): "))
        if 5 <= n <= 10:
            break
        print("Valor inválido!")

    tabuleiro = criar_tabuleiro(n)
    visivel = [['?' for _ in range(n)] for _ in range(n)]

    saida = preencher_aleatorio(tabuleiro, n)

    jogadas = set()

    while True:
        mostrar_mapa(visivel)

        try:
            l = int(input("Escolha uma linha: ")) -1
            c = int(input("Escolha uma coluna: ")) -1
        except:
            print("Digite números válidos!")
            continue

        # valida posição
        if l < 0 or l >= n or c < 0 or c >= n:
            print("Posição inválida!")
            continue

        if (l, c) in jogadas:
            print("Você já escolheu essa posição!")
            continue

        jogadas.add((l, c))
        conteudo = tabuleiro[l][c]
        visivel[l][c] = conteudo

        # regras do jogo
        if conteudo == 'S':
            print("Você encontrou a saída! Venceu!")
            break

        elif conteudo == 'A':
            print("Você caiu em um abismo! Fim de jogo.")
            break

        elif conteudo == 'M':
            dar_dica(l, c, saida)

        else:
            print("Nada encontrado... continue explorando.")

# EXECUTAR JOGO
while True:
    jogar()

    de_novo = input("\nDeseja jogar novamente? (s/n): ").lower().strip()
    
    if de_novo != 's':
        print("Obrigado por jogar! Até a próxima.")
        break 
    
    print("\n" * 3) 