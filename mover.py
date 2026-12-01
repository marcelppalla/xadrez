from tabuleiro import *
from validacoes import *

def converter_coluna(coluna:str)->int:
    """
    Converte entrada da coluna, de letra (a-h) para número (0-7)
    """
    match coluna.lower():
        case "a":
            return 0
        case "b":
            return 1
        case "c":
            return 2
        case "d":
            return 3
        case "e":
            return 4
        case "f":
            return 5
        case "g":
            return 6
        case "h":
            return 7
        case _:
            return -1

def converter_linha(linha:int)->int:
    """
    Converte a entrada das linhas para os números corretos dos índices: (1-8) para (0-7).
    """
    return 8 - int(linha)

def armazenar_capturadas(capturada:str,brancas:list,pretas:list):
    """
    Armazena peças capturadas em sua lista específica a depender da cor.
    """
    #verifica a cor da peça
    if eh_branca(capturada):
        brancas.append(capturada)
    else:
        pretas.append(capturada)

def mostrar_capturadas(capturadas):
    for i in range(len(capturadas)):
        print(capturadas[i],end=" ")


def mover(linhaIn:int,colunaIn:int,linhaFn:int,colunaFn:int,tabuleiro:list,rodada_atual:int,brancas:list,pretas:list)->bool:
        """
        Atribui " " (vazio) à posição de origem e a peça movida à posição destino.
        """
        #conversão
        linhaI=converter_linha(linhaIn)
        linhaF=converter_linha(linhaFn)
        colunaI=converter_coluna(colunaIn)
        colunaF=converter_coluna(colunaFn)

        #se os parâmetros iniciais forem válidos (dentro dos limites do tabuleiro)
        if posicao_valida(linhaI,colunaI): 
            #define a peça
            peca=tabuleiro[linhaI][colunaI]
            #chama a validação geral
            if validacao(peca,linhaI,colunaI,linhaF,colunaF,tabuleiro,rodada_atual):
                #esvazia a posição de origem deixada
                tabuleiro[linhaI][colunaI]=" "
                alvo=tabuleiro[linhaF][colunaF]
                #se houver uma peça na posição destino
                if alvo!=" ":
                    #armazena-a
                    armazenar_capturadas(alvo,brancas,pretas)
                #armazena a peca na posição destino
                tabuleiro[linhaF][colunaF]=peca
                #sinaliza que moveu
                return True
        return False