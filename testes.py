import os
import sys
import io

from tabuleiro import *
from validacoes import *
from pecas import *
from mover import *

# Como usar: coloque este arquivo na mesma pasta dos outros e rode
#   python testes.py
# Cada teste mostra OK ou FALHOU. No final aparece o resumo.

acertos = 0
falhas = 0


def verificar(descricao, condicao):
    # condicao deve ser True quando o teste passa
    global acertos, falhas
    if condicao:
        acertos += 1
        print("OK: " + descricao)
    else:
        falhas += 1
        print("FALHOU: " + descricao)


# Algumas funções do jogo usam print (ex.: "Peça inválida!").
# Estas duas funções escondem esses prints para não poluir os testes.
def silenciar():
    sys.stdout = io.StringIO()


def restaurar():
    sys.stdout = sys.__stdout__


def tabuleiro_vazio():
    return [[" "] * 8 for i in range(8)]


# tabuleiro.py
print("\ntabuleiro.py")

# criar_tabuleiro
t = criar_tabuleiro()
verificar("criar_tabuleiro: tem 8 linhas", len(t) == 8)
verificar("criar_tabuleiro: cada linha tem 8 colunas", len(t[0]) == 8 and len(t[7]) == 8)
verificar("criar_tabuleiro: rei preto em e8", t[0][4] == "r")
verificar("criar_tabuleiro: rei branco em e1", t[7][4] == "R")
verificar("criar_tabuleiro: linha 2 só com peões brancos", t[6] == ["P"] * 8)
verificar("criar_tabuleiro: linha 7 só com peões pretos", t[1] == ["p"] * 8)
verificar("criar_tabuleiro: meio do tabuleiro vazio", t[3][3] == " ")

# salvarJogo e carregar_jogo (usa um arquivo de teste, não mexe no seu xadrez.csv)
arquivo_teste = "teste_xadrez.csv"
t = criar_tabuleiro()
silenciar()
salvarJogo(arquivo_teste, t, 5, ["P", "T"], ["p"])
restaurar()
carregado = carregar_jogo(arquivo_teste)
verificar("carregar_jogo: tabuleiro igual ao salvo", carregado[0] == t)
verificar("carregar_jogo: rodada igual à salva", carregado[1] == 5)
verificar("carregar_jogo: capturadas brancas iguais", carregado[2] == ["P", "T"])
verificar("carregar_jogo: capturadas pretas iguais", carregado[3] == ["p"])

silenciar()
salvarJogo(arquivo_teste, t, 1, [], [])
restaurar()
carregado = carregar_jogo(arquivo_teste)
verificar("carregar_jogo: funciona com listas de capturadas vazias", carregado[2] == [] and carregado[3] == [])
os.remove(arquivo_teste)


# validacoes.py
print("\nvalidacoes.py")

# controlar_turno / trocar_turno / direcao_peca
verificar("controlar_turno: rodada 1 é das brancas", controlar_turno(1) == "Brancas jogam")
verificar("controlar_turno: rodada 2 é das pretas", controlar_turno(2) == "Pretas jogam")
verificar("controlar_turno: rodada 3 é das brancas", controlar_turno(3) == "Brancas jogam")
verificar("trocar_turno: 1 vira 2", trocar_turno(1) == 2)
verificar("direcao_peca: brancas sobem (devolve menos 1)", direcao_peca(1) == -1)
verificar("direcao_peca: pretas descem (1)", direcao_peca(2) == 1)

# eh_branca
verificar("eh_branca: 'P' é branca", eh_branca("P") == True)
verificar("eh_branca: 'p' não é branca", eh_branca("p") == False)
verificar("eh_branca: casa vazia não é branca", eh_branca(" ") == False)

# posicao_valida
verificar("posicao_valida: (0,0) é válida", posicao_valida(0, 0) == True)
verificar("posicao_valida: (7,7) é válida", posicao_valida(7, 7) == True)
verificar("posicao_valida: linha 8 é inválida", posicao_valida(8, 0) == False)
verificar("posicao_valida: linha menos 1 é inválida", posicao_valida(-1, 3) == False)
verificar("posicao_valida: coluna 8 é inválida", posicao_valida(3, 8) == False)

# caminho_livre
t = criar_tabuleiro()
verificar("caminho_livre: torre bloqueada pelo próprio peão", caminho_livre("t", 7, 0, 5, 0, t) == False)
verificar("caminho_livre: cavalo pula peças", caminho_livre("c", 7, 1, 5, 2, t) == True)
v = tabuleiro_vazio()
verificar("caminho_livre: torre em tabuleiro vazio", caminho_livre("t", 7, 0, 3, 0, v) == True)
verificar("caminho_livre: bispo em diagonal livre", caminho_livre("b", 7, 2, 4, 5, v) == True)
verificar("caminho_livre: movimento fora de reta/diagonal é falso", caminho_livre("t", 7, 0, 5, 1, v) == False)

# validacao (função principal)
t = criar_tabuleiro()
verificar("validacao: peão branco e2 para e4", validacao("P", 6, 4, 4, 4, t, 1) == True)
verificar("validacao: peão branco e2 para e3", validacao("P", 6, 4, 5, 4, t, 1) == True)
verificar("validacao: peão não anda 3 casas", not validacao("P", 6, 4, 3, 4, t, 1))
verificar("validacao: cavalo branco b1 para c3", validacao("C", 7, 1, 5, 2, t, 1) == True)
verificar("validacao: torre a1 bloqueada pelo peão", not validacao("T", 7, 0, 5, 0, t, 1))
verificar("validacao: não pode capturar peça da mesma cor", not validacao("T", 7, 0, 6, 0, t, 1))
verificar("validacao: origem vazia é inválida", not validacao(" ", 4, 4, 3, 4, t, 1))
verificar("validacao: destino fora do tabuleiro é inválido", not validacao("P", 6, 0, -1, 0, t, 1))
verificar("validacao: não sair do lugar é inválido", not validacao("P", 6, 4, 6, 4, t, 1))

silenciar()
resultado = validacao("p", 1, 4, 3, 4, t, 1)
restaurar()
verificar("validacao: peça preta na vez das brancas é inválida", not resultado)

v = tabuleiro_vazio()
v[4][4] = "P"
v[3][5] = "p"
verificar("validacao: peão branco captura na diagonal", validacao("P", 4, 4, 3, 5, v, 1) == True)
v[3][4] = "p"
verificar("validacao: peão não captura andando reto", not validacao("P", 4, 4, 3, 4, v, 1))

# reiVivo
verificar("reiVivo: tabuleiro inicial tem os dois reis", reiVivo(criar_tabuleiro()) == True)

v = tabuleiro_vazio()
v[7][4] = "R"
silenciar()
resultado = reiVivo(v)
restaurar()
verificar("reiVivo: só o rei branco = fim de jogo", resultado == False)

v = tabuleiro_vazio()
v[0][4] = "r"
silenciar()
resultado = reiVivo(v)
restaurar()
verificar("reiVivo: só o rei preto = fim de jogo", resultado == False)


# pecas.py   (linha e coluna são índices de 0 a 7)
print("\npecas.py")

# peão (rodada 1 = brancas, rodada 2 = pretas)
verificar("peão branco: 1 casa na primeira jogada", validacao_mov_peao(6, 0, 5, 0, 1) == True)
verificar("peão branco: 2 casas na primeira jogada", validacao_mov_peao(6, 0, 4, 0, 1) == True)
verificar("peão branco: 3 casas é inválido", not validacao_mov_peao(6, 0, 3, 0, 1))
verificar("peão branco: fora da linha inicial só anda 1", validacao_mov_peao(5, 0, 4, 0, 1) == True)
verificar("peão branco: fora da linha inicial não anda 2", not validacao_mov_peao(5, 0, 3, 0, 1))
verificar("peão branco: não anda de lado/diagonal sem capturar", not validacao_mov_peao(6, 0, 5, 1, 1))
verificar("peão branco: não anda para trás", not validacao_mov_peao(5, 0, 6, 0, 1))
verificar("peão preto: 2 casas na primeira jogada", validacao_mov_peao(1, 0, 3, 0, 2) == True)
verificar("peão preto: desce 1 casa", validacao_mov_peao(1, 0, 2, 0, 2) == True)

# captura do peão
verificar("captura peão branco: diagonal direita", validacao_captura_peao(4, 4, 3, 5, 1) == True)
verificar("captura peão branco: diagonal esquerda", validacao_captura_peao(4, 4, 3, 3, 1) == True)
verificar("captura peão branco: reto não captura", validacao_captura_peao(4, 4, 3, 4, 1) == False)
verificar("captura peão branco: não captura para trás", validacao_captura_peao(4, 4, 5, 5, 1) == False)
verificar("captura peão preto: diagonal para baixo", validacao_captura_peao(3, 3, 4, 4, 2) == True)

# torre
verificar("torre: anda na linha", validacao_mov_torre(4, 4, 4, 0) == True)
verificar("torre: anda na coluna", validacao_mov_torre(4, 4, 0, 4) == True)
verificar("torre: não anda na diagonal", validacao_mov_torre(4, 4, 2, 2) == False)

# bispo
verificar("bispo: diagonal para cima", validacao_mov_bispo(4, 4, 2, 2) == True)
verificar("bispo: diagonal para baixo", validacao_mov_bispo(4, 4, 6, 2) == True)
verificar("bispo: não anda reto", validacao_mov_bispo(4, 4, 4, 0) == False)
verificar("bispo: não anda em L", validacao_mov_bispo(4, 4, 2, 3) == False)

# dama
verificar("dama: anda reto", validacao_mov_dama(4, 4, 0, 4) == True)
verificar("dama: anda na diagonal", validacao_mov_dama(4, 4, 7, 7) == True)
verificar("dama: não anda em L", validacao_mov_dama(4, 4, 2, 5) == False)

# cavalo
verificar("cavalo: 2 na vertical e 1 na horizontal", validacao_mov_cavalo(4, 4, 2, 5) == True)
verificar("cavalo: 1 na vertical e 2 na horizontal", validacao_mov_cavalo(4, 4, 5, 2) == True)
verificar("cavalo: não anda reto", validacao_mov_cavalo(4, 4, 4, 6) == False)
verificar("cavalo: não anda na diagonal", validacao_mov_cavalo(4, 4, 6, 6) == False)

# rei
verificar("rei: 1 casa na diagonal", validacao_mov_rei(4, 4, 3, 3) == True)
verificar("rei: 1 casa de lado", validacao_mov_rei(4, 4, 4, 5) == True)
verificar("rei: 2 casas na vertical é inválido", validacao_mov_rei(4, 4, 2, 4) == False)
verificar("rei: 2 casas na horizontal é inválido", validacao_mov_rei(4, 4, 4, 6) == False)


# mover.py   (mover recebe a entrada como texto: linha e coluna)
print("\nmover.py")

# converter_coluna / converter_linha
verificar("converter_coluna: 'a' vira 0", converter_coluna("a") == 0)
verificar("converter_coluna: 'h' vira 7", converter_coluna("h") == 7)
verificar("converter_coluna: aceita maiúscula", converter_coluna("H") == 7)
verificar("converter_coluna: letra inválida vira menos 1", converter_coluna("z") == -1)
verificar("converter_linha: '1' vira 7", converter_linha("1") == 7)
verificar("converter_linha: '8' vira 0", converter_linha("8") == 0)
verificar("converter_linha: '2' vira 6", converter_linha("2") == 6)

# armazenar_capturadas
brancas = []
pretas = []
armazenar_capturadas("P", brancas, pretas)
verificar("armazenar_capturadas: peça branca vai para a lista das brancas", brancas == ["P"] and pretas == [])
armazenar_capturadas("p", brancas, pretas)
verificar("armazenar_capturadas: peça preta vai para a lista das pretas", brancas == ["P"] and pretas == ["p"])

# mover (função principal)
t = criar_tabuleiro()
brancas = []
pretas = []
resultado = mover("2", "e", "4", "e", t, 1, brancas, pretas)
verificar("mover: e2 para e4 devolve True", resultado == True)
verificar("mover: peão foi para e4", t[4][4] == "P")
verificar("mover: e2 ficou vazia", t[6][4] == " ")

t = criar_tabuleiro()
resultado = mover("2", "e", "5", "e", t, 1, [], [])
verificar("mover: e2 para e5 devolve False", resultado == False)
verificar("mover: jogada inválida não altera o tabuleiro", t == criar_tabuleiro())

t = criar_tabuleiro()
silenciar()
resultado = mover("7", "e", "5", "e", t, 1, [], [])
restaurar()
verificar("mover: mover peça preta na vez das brancas devolve False", resultado == False)

t = criar_tabuleiro()
resultado = mover("2", "z", "4", "z", t, 1, [], [])
verificar("mover: coluna inexistente devolve False", resultado == False)

# captura
v = tabuleiro_vazio()
v[4][4] = "P"
v[3][5] = "p"
brancas = []
pretas = []
resultado = mover("4", "e", "5", "f", v, 1, brancas, pretas)
verificar("mover: captura devolve True", resultado == True)
verificar("mover: peão branco ocupa a casa capturada", v[3][5] == "P")
verificar("mover: peça capturada vai para a lista das pretas", pretas == ["p"])


# resumo
print("\nResultado: " + str(acertos) + " acertos, " + str(falhas) + " falhas")
if falhas == 0:
    print("Todos os testes passaram!")