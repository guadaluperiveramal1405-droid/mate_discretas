import tkinter as tk
from tkinter import ttk

def OR(a, b):
    return int(a or b)

def mostrar_tabla():
    resultado.delete("1.0", tk.END)
    resultado.insert(tk.END, "Tabla de verdad OR\n")
    resultado.insert(tk.END, "A B | A OR B\n")
    
    for A in [0, 1]:
        for B in [0, 1]:
            resultado.insert(tk.END, f"{A} {B} | {OR(A,B)}\n")

# ventana
ventana = tk.Tk()
ventana.title("Tabla de Verdad OR")
ventana.geometry("300x220")

titulo = ttk.Label(ventana, text="Operador Lógico OR", font=("Arial", 14))
titulo.pack(pady=10)

boton = ttk.Button(ventana, text="Mostrar tabla", command=mostrar_tabla)
boton.pack(pady=10)

resultado = tk.Text(ventana, height=6, width=20)
resultado.pack()

ventana.mainloop()