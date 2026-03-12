import tkinter as tk
from tkinter import messagebox

def obtener_datos():
    try:
        A = set(entrada_conjunto.get().replace(" ","").split(","))
        pares = entrada_relacion.get().split(";")
        R = set()

        for p in pares:
            a,b = p.strip().split(",")
            R.add((a,b))

        verificar(A,R)

    except:
        messagebox.showerror("Error","Formato incorrecto")

def es_reflexiva(A,R):
    for a in A:
        if (a,a) not in R:
            return False
    return True

def es_simetrica(R):
    for (a,b) in R:
        if (b,a) not in R:
            return False
    return True

def es_transitiva(R):
    for (a,b) in R:
        for (c,d) in R:
            if b == c and (a,d) not in R:
                return False
    return True

def verificar(A,R):
    r = es_reflexiva(A,R)
    s = es_simetrica(R)
    t = es_transitiva(R)

    resultado = f"Reflexiva: {r}\nSimétrica: {s}\nTransitiva: {t}\n"

    if r and s and t:
        resultado += "\nEs una relación de equivalencia"
    else:
        resultado += "\nNo es una relación de equivalencia"

    label_resultado.config(text=resultado)

# Ventana
ventana = tk.Tk()
ventana.title("Relaciones de Equivalencia")
ventana.geometry("400x300")

tk.Label(ventana,text="Conjunto A (ej: 1,2,3)").pack()
entrada_conjunto = tk.Entry(ventana)
entrada_conjunto.pack()

tk.Label(ventana,text="Relación R (ej: 1,1;1,2;2,1)").pack()
entrada_relacion = tk.Entry(ventana)
entrada_relacion.pack()

tk.Button(ventana,text="Verificar",command=obtener_datos).pack(pady=10)

label_resultado = tk.Label(ventana,text="")
label_resultado.pack()

ventana.mainloop()