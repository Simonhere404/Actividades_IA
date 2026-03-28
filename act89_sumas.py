import tkinter as tk
from tkinter import messagebox

# Actividad 8
lista1 = []

# Actividad 9
lista2 = []
suma2 = 0

def agregar1():
    try:
        num = int(txt_a1.get())
    except:
        messagebox.showerror("Error", "Escribe un entero")
        return

    if num == 0:
        total = sum(lista1)
        lbl1.config(text="Lista: " + str(lista1) + "\nCantidad: " + str(len(lista1)) + "\nSuma total: " + str(total))
    else:
        lista1.append(num)
        lbl1.config(text="Suma acumulada: " + str(sum(lista1)))

    txt_a1.delete(0, tk.END)
    txt_a1.focus()

def limpiar1():
    global lista1
    lista1 = []
    lbl1.config(text="")
    txt_a1.delete(0, tk.END)
    txt_a1.focus()

def agregar2():
    global suma2

    try:
        num = int(txt_a2.get())
    except:
        messagebox.showerror("Error", "Escribe un entero")
        return

    lista2.append(num)
    suma2 = suma2 + num

    if suma2 > 100:
        lbl2.config(text="Suma parcial: " + str(suma2) + "\nCantidad: " + str(len(lista2)) + "\nLista: " + str(lista2) + "\nSuma final: " + str(suma2))
    else:
        lbl2.config(text="Suma parcial: " + str(suma2))

    txt_a2.delete(0, tk.END)
    txt_a2.focus()

def limpiar2():
    global lista2, suma2
    lista2 = []
    suma2 = 0
    lbl2.config(text="")
    txt_a2.delete(0, tk.END)
    txt_a2.focus()

def volver(v):
    v.destroy()
    import ventana
    ventana.abrir()

def abrir():
    global txt_a1, lbl1, txt_a2, lbl2

    v = tk.Tk()
    v.title("Actividad 8 y 9")
    v.geometry("720x500")
    v.resizable(False, False)

    tk.Label(v, text="Actividad 8 y 9 - Sumas", font=("Arial", 14, "bold")).pack(pady=10)

    # Actividad 8
    tk.Label(v, text="Actividad 8 - Suma acumulativa").pack(pady=5)
    m1 = tk.Frame(v)
    m1.pack(pady=8)

    tk.Label(m1, text="Ingresa números, termina con 0:").grid(row=0, column=0, padx=10, pady=8)
    txt_a1 = tk.Entry(m1, width=20)
    txt_a1.grid(row=0, column=1, padx=10, pady=8)
    tk.Button(m1, text="Agregar", command=agregar1, width=12).grid(row=0, column=2, padx=5)
    tk.Button(m1, text="Limpiar", command=limpiar1, width=12).grid(row=0, column=3, padx=5)

    lbl1 = tk.Label(v, text="", justify="left")
    lbl1.pack(pady=8)

    # Actividad 9
    tk.Label(v, text="Actividad 9 - Hasta superar 100").pack(pady=10)
    m2 = tk.Frame(v)
    m2.pack(pady=8)

    tk.Label(m2, text="Ingresa números enteros:").grid(row=0, column=0, padx=10, pady=8)
    txt_a2 = tk.Entry(m2, width=20)
    txt_a2.grid(row=0, column=1, padx=10, pady=8)
    tk.Button(m2, text="Agregar", command=agregar2, width=12).grid(row=0, column=2, padx=5)
    tk.Button(m2, text="Limpiar", command=limpiar2, width=12).grid(row=0, column=3, padx=5)

    lbl2 = tk.Label(v, text="", justify="left")
    lbl2.pack(pady=8)

    tk.Button(v, text="Volver", command=lambda: volver(v), width=15).pack(pady=10)

    txt_a1.focus()
    v.mainloop()

if __name__ == "__main__":
    abrir()
