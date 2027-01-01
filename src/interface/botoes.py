
import tkinter as tk

from src.config import COR4, COR5


def criar_botoes(frame_corpo, entrar_valores, limpar_tela, calcular):
    """Cria todos os botões da calculadora."""

    fonte = ("ivy", 13, "bold")

    def criar_botao(texto, comando, x, y, largura=5, cor=COR4):
        botao = tk.Button(
            frame_corpo,
            command=comando,
            text=texto,
            width=largura,
            height=2,
            bg=cor,
            font=fonte,
            relief=tk.RAISED,
            overrelief=tk.RIDGE
        )

        botao.place(x=x, y=y)

    # --------------------------------------------------------
    # BOTÕES DE OPERAÇÃO
    # --------------------------------------------------------

    criar_botao("C", limpar_tela, 0, 0, largura=11)
    criar_botao("%", lambda: entrar_valores("%"), 118, 0)
    criar_botao("/", lambda: entrar_valores("/"), 177, 0, cor=COR5)

    criar_botao("*", lambda: entrar_valores("*"), 177, 52, cor=COR5)
    criar_botao("-", lambda: entrar_valores("-"), 177, 104, cor=COR5)
    criar_botao("+", lambda: entrar_valores("+"), 177, 156, cor=COR5)

    criar_botao(".", lambda: entrar_valores("."), 118, 208)
    criar_botao("=", calcular, 177, 208, cor=COR5)

    # --------------------------------------------------------
    # BOTÕES NUMÉRICOS
    # --------------------------------------------------------

    # Linha 1
    criar_botao("7", lambda: entrar_valores("7"), 0, 52)
    criar_botao("8", lambda: entrar_valores("8"), 59, 52)
    criar_botao("9", lambda: entrar_valores("9"), 118, 52)

    # Linha 2
    criar_botao("6", lambda: entrar_valores("6"), 0, 104)
    criar_botao("5", lambda: entrar_valores("5"), 59, 104)
    criar_botao("4", lambda: entrar_valores("4"), 118, 104)

    # Linha 3
    criar_botao("3", lambda: entrar_valores("3"), 0, 156)
    criar_botao("2", lambda: entrar_valores("2"), 59, 156)
    criar_botao("1", lambda: entrar_valores("1"), 118, 156)

    # Linha 4
    criar_botao("0", lambda: entrar_valores("0"), 0, 208, largura=11)
