import tkinter as tk
from tkinter import ttk

# Función NOT
def NOT(a):
    return int(not a)

# Función para mostrar la tabla en la ventana
def mostrar_tabla():
    salida.delete("1.0", tk.END)
    salida.insert(tk.END, "Tabla de verdad NOT\n")
    salida.insert(tk.END, "A | NOT A\n")
    
    for A in [0, 1]:
        salida.insert(tk.END, f"{A} | {NOT(A)}\n")

# Crear ventana
ventana = tk.Tk()
ventana.title("Tabla de Verdad NOT")
ventana.geometry("280x180")

titulo = ttk.Label(ventana, text="Operador Lógico NOT", font=("Arial", 14))
titulo.pack(pady=10)

boton = ttk.Button(ventana, text="Mostrar tabla", command=mostrar_tabla)
boton.pack(pady=10)

salida = tk.Text(ventana, height=5, width=20)
salida.pack()

ventana.mainloop()