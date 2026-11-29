from validacoes import *
from mover import *
from tabuleiro import *

#define se criará um tabuleiro novo ou carregará um antigo
carregar=input("Carregar jogo?S/N ").lower()
if carregar=="s":
    arquivo="xadrez.csv"
    tabuleiro=carregar_jogo(arquivo)[0]
    rodada_atual=carregar_jogo(arquivo)[1]
    brancas_capturadas=carregar_jogo(arquivo)[2]
    pretas_capturadas=carregar_jogo(arquivo)[3]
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
            salvarJogo("xadrez.csv",tabuleiro,rodada_atual,brancas_capturadas,pretas_capturadas)
        exit()
    f=input("Posição de destino (linha/coluna): ")
    print()

    linhaI=i[0]
    colunaI=i[1]
    linhaF=f[0]
    colunaF=f[1]
    
    if mover(linhaI,colunaI,linhaF,colunaF,tabuleiro,rodada_atual,brancas_capturadas,pretas_capturadas):
        rodada_atual=trocar_turno(rodada_atual)
    else:
        print("Jogada inválida!")