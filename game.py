from validacoes import *
from mover import *
from tabuleiro import *

def main():
    """
    Gere loop de jogo e define valores iniciais das variáveis (carregadas ou novas)
    """
    #define se criará um tabuleiro novo ou carregará um antigo
    carregar=input("Carregar jogo?S/N ").lower()
    print()
    if carregar=="s":
        try:
            arquivo="xadrez.csv"
            #salva retorno do carregamento em variável de lista
            retorno=carregar_jogo(arquivo)
            tabuleiro=retorno[0]
            rodada_atual=retorno[1]
            brancas_capturadas=retorno[2]
            pretas_capturadas=retorno[3]
            print("Jogo carregado!")           #no caso de o arquivo ter sido alterado manualmente
        except (FileNotFoundError,IndexError,ValueError):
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
                except OSError:
                        #se der algum erro de output, printa a mensagem
                        print("Não foi possível salvar o jogo")
            exit()
        f=input("Posição de destino (linha/coluna): ")
        print()

        try:
            #verifica se entrada contém mais de 2 caracteres
            if len(i)>2 or len(f)>2:
                raise ValueError
            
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

if __name__=="__main__":
     main()