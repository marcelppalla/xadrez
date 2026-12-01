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

def mostrar_tabuleiro(tabuleiro:list):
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

def salvarJogo(nome_arquivo:str,tabuleiro:list,rodada_atual:int,brancas:list,pretas:list):
    """
    Salva o estado do tabuleiro, da rodada atual e das peças capturadas no arquivo "xadrez.csv".
    """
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
        print("Jogo Salvo!")

def carregar_jogo(nome_arquivo:str)->list:
    """
    Lê o arquivo "xadrez.csv" e carrega os dados salvos.
    """
    #abre o arquivo no modo leitura
    with open(nome_arquivo,"r",encoding="utf-8",newline="") as arquivo:
        leitura= csv.reader(arquivo)
        capturadas=[]
        tabuleiro_carregado=[]
        rodada_carregada=0
        L=0
        for linha in leitura:
            #recolhe células (peças) do arquivo até a linha 7
            if L<8:
                linha_tabuleiro=[]
                C=0
                while C < 8:
                    linha_tabuleiro.append(linha[C])
                    C+=1
                tabuleiro_carregado.append(linha_tabuleiro)
            #na linha 8 recolhe a rodada
            if L==8: #leitura[8]
                rodada_carregada=int(linha[0])
            #na linha 9 e 10 recolhe as capturadas, brancas e pretas, respectivamente 
            if L>8:
                capturadas.append(carregar_capturadas(linha))
            L+=1
    return [tabuleiro_carregado,rodada_carregada,capturadas[0],capturadas[1]]

def carregar_capturadas(linha:list)->list:
    """
    Converte conjunto de peças capturadas na linha em uma lista contendo-as
    """
    lista_capturadas=[]
    for peca in linha:
        lista_capturadas.append(peca)
    return lista_capturadas