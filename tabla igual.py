import tkinter as tk
from tkinter import ttk

def NOT(a):
    return int(not a)

def mostrar_tabla():
    resultado.delete("1.0", tk.END)
    resultado.insert(tk.END, "Tabla de verdad NOT\n")
    resultado.insert(tk.END, "A | NOT A\n")
    
    for A in [0, 1]:
        resultado.insert(tk.END, f"{A} | {NOT(A)}\n")

# ventana principal
ventana = tk.Tk()
ventana.title("Tabla de Verdad NOT")
ventana.geometry("300x200")

titulo = ttk.Label(ventana, text="Operador Lógico NOT", font=("Arial", 14))
titulo.pack(pady=10)

boton = ttk.Button(ventana, text="Mostrar tabla", command=mostrar_tabla)
boton.pack(pady=10)

resultado = tk.Text(ventana, height=5, width=20)
resultado.pack()

ventana.mainloop()