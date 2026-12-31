# Importando o Tkinter
import tkinter as tk
from tkinter import ttk

cor1 = "#3b3b3b" #Preto
car2 = "#feffff" #Branco
cor3 = "#38576b" # Azul escuro
cor4 = "#ECEFF1" #Cinza escuro
cor5 = "#FFAB40" #laranja


janela = tk.Tk()
janela.title("Calculadora")
janela.geometry("235x310")

#Criando telas
frame_tela = tk.Frame(janela, width=235, height=55, bg=cor3)
frame_tela.grid(row=0, column=0)

frame_corpo = tk.Frame(janela, width=235, height=268)
frame_corpo.grid(row=1, column=0)


# Função para calcular]
def calcular():
    resultados = eval(todos_valores)
    print(resultados)



# Função limpar tela
def limpar_tela():
    global todos_valores
    todos_valores = ' '
    valor_texto.set(todos_valores)




# variavel todos os valores

todos_valores = ' '

def entrar_valores(event):

    global todos_valores
    todos_valores = todos_valores + str(event)

    valor_texto.set(todos_valores)
valor_texto = tk.StringVar()


# CRIANDO LABEL

app_label = tk.Label(frame_tela, textvariable=valor_texto, width=16, height=2, padx=7, relief=tk.FLAT, anchor="e", justify=tk.RIGHT, font=("ivy", 17, "bold"), bg=cor3,)
app_label.place(x=0,y=0)



# Criando botões com .place()

     # bUTÕES FUNCIONAIS
b_00 = tk.Button(frame_corpo,command=limpar_tela, text="C", width=11, height=2, bg=cor4, font=("ivy", 13, "bold"), relief=tk.RAISED, overrelief=tk.RIDGE)
b_00.place(x=0, y=0)
b_01 = tk.Button(frame_corpo, command= lambda: entrar_valores('%'), text="%", width=5, height=2, bg=cor4,font=("ivy", 13, "bold"), relief=tk.RAISED, overrelief=tk.RIDGE)
b_01.place(x=118, y=0)
b_02 = tk.Button(frame_corpo,command= lambda: entrar_valores('/'), text="/", width=5, height=2, bg=cor5, font=("ivy", 13, "bold"), relief=tk.RAISED, overrelief=tk.RIDGE)
b_02.place(x=177, y=0)
b_03 = tk.Button(frame_corpo,command= lambda: entrar_valores('*') ,text="*", width=5, height=2, bg=cor5, font=("ivy", 13, "bold"), relief=tk.RAISED, overrelief=tk.RIDGE)
b_03.place(x=177, y=52)
b_04 = tk.Button(frame_corpo,command= lambda: entrar_valores('-') ,text="-", width=5, height=2, bg=cor5, font=("ivy", 13, "bold"), relief=tk.RAISED, overrelief=tk.RIDGE)
b_04.place(x=177, y=104)
b_05 = tk.Button(frame_corpo, command= lambda: entrar_valores('+'),text="+", width=5, height=2, bg=cor5, font=("ivy", 13, "bold"), relief=tk.RAISED, overrelief=tk.RIDGE)
b_05.place(x=177, y=156)
b_06 = tk.Button(frame_corpo, command= lambda: entrar_valores('.'),text=".", width=5, height=2, bg=cor4,font=("ivy", 13, "bold"), relief=tk.RAISED, overrelief=tk.RIDGE)
b_06.place(x=118, y=208)
b_07 = tk.Button(frame_corpo, command= calcular, text="=", width=5, height=2, bg=cor5, font=("ivy", 13, "bold"), relief=tk.RAISED, overrelief=tk.RIDGE)
b_07.place(x=177, y=208)

    # bUTÕES NÚMERICOS
b_7 = tk.Button(frame_corpo, command= lambda: entrar_valores('7'),text="7", width=5, height=2, bg=cor4,font=("ivy", 13, "bold"), relief=tk.RAISED, overrelief=tk.RIDGE)
b_7.place(x=0, y=52)
b_8 = tk.Button(frame_corpo, command= lambda: entrar_valores('8'), text="8", width=5, height=2, bg=cor4,font=("ivy", 13, "bold"), relief=tk.RAISED, overrelief=tk.RIDGE)
b_8.place(x=59, y=52)
b_9 = tk.Button(frame_corpo, command= lambda: entrar_valores('9'), text="9", width=5, height=2, bg=cor4,font=("ivy", 13, "bold"), relief=tk.RAISED, overrelief=tk.RIDGE)
b_9.place(x=118, y=52)
b_6= tk.Button(frame_corpo, command= lambda: entrar_valores('6'),text="6", width=5, height=2, bg=cor4,font=("ivy", 13, "bold"), relief=tk.RAISED, overrelief=tk.RIDGE)
b_6.place(x=0, y=104)
b_5 = tk.Button(frame_corpo, command= lambda: entrar_valores('5'),text="5", width=5, height=2, bg=cor4,font=("ivy", 13, "bold"), relief=tk.RAISED, overrelief=tk.RIDGE)
b_5.place(x=59, y=104)
b_4 = tk.Button(frame_corpo, command= lambda: entrar_valores('4'),text="4", width=5, height=2, bg=cor4,font=("ivy", 13, "bold"), relief=tk.RAISED, overrelief=tk.RIDGE)
b_4.place(x=118, y=104)
b_3 = tk.Button(frame_corpo, command= lambda: entrar_valores('3'),text="3", width=5, height=2, bg=cor4,font=("ivy", 13, "bold"), relief=tk.RAISED, overrelief=tk.RIDGE)
b_3.place(x=0, y=156)
b_2 = tk.Button(frame_corpo, command= lambda: entrar_valores('2'),text="2", width=5, height=2, bg=cor4,font=("ivy", 13, "bold"), relief=tk.RAISED, overrelief=tk.RIDGE)
b_2.place(x=59, y=156)
b_1 = tk.Button(frame_corpo, command= lambda: entrar_valores('1'),text="1", width=5, height=2, bg=cor4,font=("ivy", 13, "bold"), relief=tk.RAISED, overrelief=tk.RIDGE)
b_1.place(x=118, y=156)
b_000 = tk.Button(frame_corpo,command= lambda: entrar_valores('0'),text="0", width=11, height=2, bg=cor4, font=("ivy", 13, "bold"), relief=tk.RAISED, overrelief=tk.RIDGE)
b_000.place(x=0, y=208)



janela.mainloop()