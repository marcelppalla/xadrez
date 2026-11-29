import csv

def criar_tabuleiro():
    """
    Cria o tabuleiro 8x8 e posiciona todas as peças no estado inicial do jogo de xadrez.
    """
    tabuleiro = [
        [" ", " ", " ", " ", " ", " ", " ", " "]
        for i in range(8)
    ]

    # peças pretas 
    tabuleiro[0] = ["t", "c", "b", "d", "r", "b", "c", "t"]
    tabuleiro[1] = ["p", "p", "p", "p", "p", "p", "p", "p"]

    # peças brancas
    tabuleiro[6] = ["P", "P", "P", "P", "P", "P", "P", "P"]
    tabuleiro[7] = ["T", "C", "B", "D", "R", "B", "C", "T"]

    return tabuleiro

def mostrar_tabuleiro(tabuleiro):
    """
    Mostra o tabuleiro com as letras das colunas e os números das linhas.
    """
    print("\n    a   b   c   d   e   f   g   h")
    print("  +---+---+---+---+---+---+---+---+")

    for i in range(8):
        print(8 - i, end=" |")

        for j in range(8):
            print(f" {tabuleiro[i][j]} |", end="")

        print(f" {8 - i}")
        print("  +---+---+---+---+---+---+---+---+")
    print("\n    a   b   c   d   e   f   g   h")

def eh_branca(peca):
    """
    Verifica se a peça pertence às brancas usando apenas comparação explícita de strings.
    """
    if peca == "P" or peca == "T" or peca == "C" or peca == "B" or peca == "D" or peca == "R":
        return True
    return False


def salvarJogo(nome_arquivo,tabuleiro,rodada_atual,brancas,pretas):
    try:    
        with open(nome_arquivo,"w", encoding="utf-8",newline="") as arquivo:
            printer=csv.writer(arquivo)
            #salva linha por linha do tabuleiro no arquivo csv
            for linha in tabuleiro:
                printer.writerow(linha)
            #salva a rodada atual
            printer.writerow([rodada_atual]) #[8]
            #salva pecas capturadas brancas
            printer.writerow(brancas) #[9]
            #salva pecas capturadas pretas
            printer.writerow(pretas) #[10]
    except FileNotFoundError:
        print("Arquivo não encontrado!")

def carregar_jogo(nome_arquivo):
    try:    
        with open(nome_arquivo,"r",encoding="utf-8",newline="") as arquivo:
            leitura= csv.reader(arquivo)
            capturadas=[]
            tabuleiro_carregado=[]
            rodada_carregada=0
            L=0
            for linha in leitura:
                if L<8:
                    linha_tabuleiro=[]
                    C=0
                    while C < 8:
                        linha_tabuleiro.append(linha[C])
                        C+=1
                    tabuleiro_carregado.append(linha_tabuleiro)
                if L==8: #leitura[8]
                    rodada_carregada=int(linha[0])
                if L>8:
                    capturadas.append(carregar_capturadas(nome_arquivo,linha))
                L+=1
        return [tabuleiro_carregado,rodada_carregada,capturadas[0],capturadas[1]]
    except FileNotFoundError:                          #brancas     #pretas
        print("Arquivo não encontrado!")
        exit()

def carregar_capturadas(nome_arquivo,linha):
    lista_capturadas=[]
    for peca in linha:
        lista_capturadas.append(peca)
    return lista_capturadas