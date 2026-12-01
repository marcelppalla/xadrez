from validacoes import *
from mover import *
from tabuleiro import *

#define se criará um tabuleiro novo ou carregará um antigo
carregar=input("Carregar jogo?S/N ").lower()
print()
if carregar=="s":
    try:
        arquivo="xadrez.csv"
        tabuleiro=carregar_jogo(arquivo)[0]
        rodada_atual=carregar_jogo(arquivo)[1]
        brancas_capturadas=carregar_jogo(arquivo)[2]
        pretas_capturadas=carregar_jogo(arquivo)[3]
        print("Jogo carregado!")
    except FileNotFoundError:
        #se o arquivo não for encontrado, usa as inicializações padrões
        print("Nenhum jogo salvo encontrado.\nNovo jogo criado.")
        tabuleiro=criar_tabuleiro()
        rodada_atual=1
        brancas_capturadas=[]
        pretas_capturadas=[]

else:
    tabuleiro=criar_tabuleiro()
    rodada_atual=1
    brancas_capturadas=[]
    pretas_capturadas=[]

while reiVivo(tabuleiro):
    print("Rodada: "+str(rodada_atual))
    print()
    mostrar_capturadas(pretas_capturadas)
    print()
    mostrar_tabuleiro(tabuleiro)
    print()
    mostrar_capturadas(brancas_capturadas)
    print()
    print(controlar_turno(rodada_atual)+"!")
    print()

    print("Digite \"S\" para sair")
    i=input("Posição da peça a mover (linha/coluna): ").lower()
    if i=="s":
        salvar=input("Salvar jogo?S/N ").lower()
        if salvar=="s":
            try:
                salvarJogo("xadrez.csv",tabuleiro,rodada_atual,brancas_capturadas,pretas_capturadas)
            except FileNotFoundError:
                    #se o arquivo não for encontrado, printa mensagem
                    print("Não foi possível salvar o jogo")
        exit()
    f=input("Posição de destino (linha/coluna): ")
    print()
    try:
        #entrada diferente da esperada pode gerar erro de index 
        linhaI=i[0]
        colunaI=i[1]
        linhaF=f[0]
        colunaF=f[1]
        #mover() possui função de conversão que pode lançar exceção
        if mover(linhaI,colunaI,linhaF,colunaF,tabuleiro,rodada_atual,brancas_capturadas,pretas_capturadas):
            rodada_atual=trocar_turno(rodada_atual)    
        else:
            print("Jogada inválida!")
    except (ValueError, IndexError):
            print("Entrada inválida!\nexemplo de entrada correta:\"2a\"")  