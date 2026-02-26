import tkinter as tk
from tkinter import messagebox


def binario_a_decimal(binario: str) -> int:
    decimal = 0
    potencia = 0

    for digito in reversed(binario):
        decimal += int(digito) * (2 ** potencia)
        potencia += 1

    return decimal


def convertir():
    numero = entrada.get()

    if not numero:
        messagebox.showwarning("Advertencia", "Ingresa un número binario")
        return

    if not all(d in "01" for d in numero):
        messagebox.showerror("Error", "Solo se permiten 0 y 1")
        return

    resultado = binario_a_decimal(numero)
    etiqueta_resultado.config(text=f"Decimal: {resultado}")


# Ventana principal
ventana = tk.Tk()
ventana.title("Convertidor Binario a Decimal")
ventana.geometry("350x200")
ventana.resizable(False, False)

# Widgets
titulo = tk.Label(ventana, text="Convertidor Binario → Decimal", font=("Arial", 14))
titulo.pack(pady=10)

entrada = tk.Entry(ventana, font=("Arial", 12), justify="center")
entrada.pack(pady=5)

boton = tk.Button(ventana, text="Convertir", command=convertir)
boton.pack(pady=5)

etiqueta_resultado = tk.Label(ventana, text="", font=("Arial", 12))
etiqueta_resultado.pack(pady=10)

ventana.mainloop()
