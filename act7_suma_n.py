import tkinter as tk
from tkinter import messagebox

def sacar_suma(n):
    lista = []
    s = 0

    for i in range(1, n + 1):
        lista.append(i)
        s = s + i

    return lista, s

def resolver():
    try:
        n = int(txt_n.get())
    except:
        messagebox.showerror("Error", "Pon un número entero")
        return

    if n <= 0:
        messagebox.showerror("Error", "n debe ser positivo")
        return

    lista, s = sacar_suma(n)
    lbl_res.config(text="Secuencia: " + str(lista) + "\nResultado final: " + str(s))

def volver(v):
    v.destroy()
    import ventana
    ventana.abrir()

def abrir():
    global txt_n, lbl_res

    v = tk.Tk()
    v.title("Actividad 7")
    v.geometry("560x280")
    v.resizable(False, False)

    tk.Label(v, text="Actividad 7 - Suma hasta n", font=("Arial", 14, "bold")).pack(pady=10)

    marco = tk.Frame(v)
    marco.pack(pady=15)

    tk.Label(marco, text="Ingresa n:").grid(row=0, column=0, padx=10, pady=8)
    txt_n = tk.Entry(marco, width=22)
    txt_n.grid(row=0, column=1, padx=10, pady=8)

    tk.Button(v, text="Calcular", command=resolver, width=15).pack(pady=8)

    lbl_res = tk.Label(v, text="", justify="left", wraplength=500)
    lbl_res.pack(pady=10)

    tk.Button(v, text="Volver", command=lambda: volver(v), width=15).pack(pady=8)

    txt_n.focus()
    v.mainloop()

if __name__ == "__main__":
    abrir()
