
import tkinter as tk

from src.config import COR3, LARGURA, ALTURA, TITULO
from src.interface.botoes import criar_botoes
from src.logica.operacoes import calcular_expressao


# ============================================================
# 1. INICIALIZAÇÃO DA CALCULADORA
# ============================================================

def iniciar():

    # --------------------------------------------------------
    # CONFIGURAÇÃO DA JANELA
    # --------------------------------------------------------

    janela = tk.Tk()
    janela.title(TITULO)
    janela.geometry(f"{LARGURA}x{ALTURA}")
    janela.resizable(False, False)

    # --------------------------------------------------------
    # CRIAÇÃO DOS FRAMES
    # --------------------------------------------------------

    frame_tela = tk.Frame(
        janela,
        width=LARGURA,
        height=55,
        bg=COR3
    )
    frame_tela.grid(row=0, column=0)

    frame_corpo = tk.Frame(
        janela,
        width=LARGURA,
        height=268
    )
    frame_corpo.grid(row=1, column=0)

    # --------------------------------------------------------
    # VARIÁVEIS
    # --------------------------------------------------------

    todos_valores = ""
    finalizado = False

    valor_texto = tk.StringVar()

    # --------------------------------------------------------
    # FUNÇÃO DE CÁLCULO
    # --------------------------------------------------------

    def calcular():

        nonlocal todos_valores, finalizado

        try:

            if not todos_valores.strip():
                return

            resultado = calcular_expressao(
                todos_valores.strip()
            )

            # Remove casas decimais desnecessárias
            if isinstance(resultado, float) and resultado.is_integer():
                resultado = int(resultado)

            todos_valores = str(resultado)
            valor_texto.set(todos_valores)

            finalizado = True

        except (
            SyntaxError,
            ValueError,
            ZeroDivisionError,
            TypeError,
            OverflowError
        ):

            todos_valores = ""
            valor_texto.set("Erro")
            finalizado = True

    # --------------------------------------------------------
    # FUNÇÃO PARA LIMPAR A TELA
    # --------------------------------------------------------

    def limpar_tela():

        nonlocal todos_valores, finalizado

        todos_valores = ""
        finalizado = False

        valor_texto.set(todos_valores)

    # --------------------------------------------------------
    # FUNÇÃO PARA INSERIR VALORES
    # --------------------------------------------------------

    def entrar_valores(valor):

        nonlocal todos_valores, finalizado

        if finalizado:

            todos_valores = ""
            finalizado = False

        todos_valores += str(valor)

        valor_texto.set(todos_valores)

    # --------------------------------------------------------
    # TELA DE EXIBIÇÃO
    # --------------------------------------------------------

    app_label = tk.Label(
        frame_tela,
        textvariable=valor_texto,
        width=16,
        height=2,
        padx=7,
        relief=tk.FLAT,
        anchor="e",
        justify=tk.RIGHT,
        font=("ivy", 17, "bold"),
        bg=COR3
    )

    app_label.place(x=0, y=0)

    # --------------------------------------------------------
    # CRIAÇÃO DOS BOTÕES
    # --------------------------------------------------------

    criar_botoes(
        frame_corpo,
        entrar_valores,
        limpar_tela,
        calcular
    )

    # --------------------------------------------------------
    # EXECUÇÃO
    # --------------------------------------------------------

    janela.mainloop()
