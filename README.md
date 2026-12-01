# Xadrez em Python

Jogo de xadrez para dois jogadores no terminal, feito em Python puro, sem bibliotecas externas.

Projeto Integrador da disciplina **Algoritmos e Lógica da Programação**, do curso de **Bacharelado em Sistemas de Informação** da **Universidade Tecnológica Federal do Paraná (UTFPR)**.

---

## Sobre o projeto

O objetivo foi construir uma simulação de xadrez usando os conceitos vistos na disciplina: funções, matrizes, validação de regras, modularização e trabalho em equipe.

O tabuleiro é uma matriz 8x8 exibida no terminal. Os jogadores se alternam digitando a posição de origem e a de destino de cada jogada. O programa valida cada movimento e registra as peças capturadas. A partida pode ser salva e retomada depois.

### Funcionalidades

- Tabuleiro 8x8 com todas as peças nas posições iniciais
- Movimento de todas as peças: peão, torre, cavalo, bispo, dama e rei
- Avanço de duas casas no primeiro movimento do peão e captura na diagonal
- Verificação de caminho livre para torre, bispo e dama (o cavalo pode pular peças)
- Bloqueio de captura de peças da mesma cor
- Controle e troca de turnos entre brancas e pretas
- Listas de peças capturadas de cada lado, exibidas acima e abaixo do tabuleiro
- Salvar e carregar a partida em arquivo CSV (`xadrez.csv`)
- Tratamento de entradas inválidas sem encerrar o programa
- Fim de jogo quando um dos reis é capturado

---

## Como executar

### Requisitos

- **Python 3.10 ou superior** (o código usa `match/case`)

### Rodando o jogo

```bash
git clone https://github.com/marcelppalla/xadrez.git
cd xadrez
python game.py
```

Ao iniciar, o programa pergunta se você quer carregar um jogo salvo:

```
Carregar jogo?S/N
```

Se não houver um `xadrez.csv` válido na pasta, uma nova partida é criada.

---

## Como jogar

As brancas começam. A cada rodada, o programa pede duas posições, sempre no formato **linha + coluna**:

```
Posição da peça a mover (linha/coluna): 2e
Posição de destino (linha/coluna): 4e
```

> A ordem é **número primeiro, letra depois** (`2e`, e não `e2` como na notação tradicional).

- **Linhas:** de `1` a `8` (as brancas começam nas linhas 1 e 2)
- **Colunas:** de `a` a `h`
- Digite **`S`** na posição de origem para sair. O programa pergunta se você quer salvar a partida antes de fechar.

### Legenda das peças

Peças **brancas** em letras maiúsculas e **pretas** em minúsculas:

| Peça   | Branca | Preta |
|--------|:------:|:-----:|
| Peão   | `P`    | `p`   |
| Torre  | `T`    | `t`   |
| Cavalo | `C`    | `c`   |
| Bispo  | `B`    | `b`   |
| Dama   | `D`    | `d`   |
| Rei    | `R`    | `r`   |

### Exemplo do tabuleiro

```
    a   b   c   d   e   f   g   h
  +---+---+---+---+---+---+---+---+
8 | t | c | b | d | r | b | c | t | 8
  +---+---+---+---+---+---+---+---+
7 | p | p | p | p | p | p | p | p | 7
  +---+---+---+---+---+---+---+---+
6 |   |   |   |   |   |   |   |   | 6
  +---+---+---+---+---+---+---+---+
  ...
  +---+---+---+---+---+---+---+---+
2 | P | P | P | P | P | P | P | P | 2
  +---+---+---+---+---+---+---+---+
1 | T | C | B | D | R | B | C | T | 1
  +---+---+---+---+---+---+---+---+
    a   b   c   d   e   f   g   h
```

---

## Estrutura do projeto

| Arquivo          | Responsabilidade |
|------------------|------------------|
| `game.py`        | Ponto de entrada. Loop principal, leitura das jogadas, menu de carregar/salvar |
| `tabuleiro.py`   | Criação e exibição do tabuleiro, salvamento e carregamento em CSV |
| `mover.py`       | Conversão das coordenadas digitadas, execução do movimento e registro das capturas |
| `validacoes.py`  | Regras gerais: limites do tabuleiro, turnos, cor das peças, caminho livre e fim de jogo |
| `pecas.py`       | Regras de movimento específicas de cada peça |
| `testes.py`      | Testes automatizados das funções do jogo |
| `relatorio.pdf`  | Relatório técnico do projeto |

### Fluxo de uma jogada

1. `game.py` lê a origem e o destino digitados
2. `mover.py` converte as coordenadas (ex.: `2e` → linha 6, coluna 4 da matriz)
3. `validacoes.py` verifica limites, turno, cor da peça, caminho livre e captura
4. `pecas.py` confere se o movimento é válido para aquela peça
5. Se tudo estiver certo, o tabuleiro é atualizado e o turno passa para o adversário

### Formato do arquivo salvo

O `xadrez.csv` guarda a partida em 11 linhas:

- **Linhas 1 a 8:** o tabuleiro
- **Linha 9:** número da rodada atual
- **Linha 10:** peças brancas capturadas
- **Linha 11:** peças pretas capturadas

---

## Testes

O projeto tem uma bateria de testes própria, sem dependências externas:

```bash
python testes.py
```

Cada teste mostra `OK` ou `FALHOU`, e um resumo aparece no final. Atualmente são **97 testes, todos passando**. Eles cobrem a criação do tabuleiro, o salvamento e o carregamento, as validações, o movimento de cada peça e as capturas.

Os testes de salvamento usam um arquivo temporário próprio (`teste_xadrez.csv`), então seu `xadrez.csv` não é alterado.

---

## Equipe

| Integrante | Responsabilidade |
|------------|------------------|
| **Gabriel Monteiro Martins Quintanilha** | Estrutura do jogo e tabuleiro |
| **Thiago Luis Soldorio** | Peças de movimento linear (torre, bispo, dama) e caminho livre |
| **Anderson Massaro Takihara** | Rei, cavalo e sistema de capturas |
| **Marcel Augusto Petrelli Palla** | Peão, controle de turnos e qualidade |

**Professor:** Prof. Dr. Maurício Correia Lemes Neto

---

<sub>UTFPR · Bacharelado em Sistemas de Informação · Algoritmos e Lógica da Programação</sub>