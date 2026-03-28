import tkinter as tk
from tkinter import messagebox

# Actividad 4
# Actividad 5
# Actividad 6

lista_intentos = []

def es_menor_10(n):
    if n < 10:
        return True
    else:
        return False

def esta_rango(n):
    if n > 0 and n < 20:
        return True
    else:
        return False

def hacer_menor():
    try:
        num = int(txt_num.get())
    except:
        messagebox.showerror("Error", "Escribe un entero")
        return

    lista_intentos.append(num)

    if es_menor_10(num):
        malas = 0
        for x in lista_intentos:
            if es_menor_10(x) == False:
                malas += 1

        lbl_res.config(text="Número correcto: " + str(num) + "\nIntentos: " + str(len(lista_intentos)) + "\nIncorrectos: " + str(malas))
    else:
        messagebox.showerror("Error", "Debe ser menor que 10")

    ver_historial()
    txt_num.delete(0, tk.END)
    txt_num.focus()

def hacer_rango():
    try:
        num = int(txt_num.get())
    except:
        messagebox.showerror("Error", "Escribe un entero")
        return

    lista_intentos.append(num)

    if esta_rango(num):
        malas = 0
        for x in lista_intentos:
            if esta_rango(x) == False:
                malas += 1

        lbl_res.config(text="Número correcto: " + str(num) + "\nIntentos: " + str(len(lista_intentos)) + "\nIncorrectos: " + str(malas))
    else:
        messagebox.showerror("Error", "Debe estar en (0,20)")

    ver_historial()
    txt_num.delete(0, tk.END)
    txt_num.focus()

def ver_historial():
    caja.delete("1.0", tk.END)

    if len(lista_intentos) == 0:
        caja.insert(tk.END, "Sin intentos")
        return

    for i in range(len(lista_intentos)):
        caja.insert(tk.END, str(i + 1) + ". " + str(lista_intentos[i]) + "\n")

def limpiar():
    global lista_intentos
    lista_intentos = []
    lbl_res.config(text="")
    caja.delete("1.0", tk.END)
    txt_num.delete(0, tk.END)
    txt_num.focus()

def volver(v):
    v.destroy()
    import ventana
    ventana.abrir()

def abrir():
    global txt_num, lbl_res, caja

    v = tk.Tk()
    v.title("Actividad 4 5 6")
    v.geometry("560x500")
    v.resizable(False, False)

    tk.Label(v, text="Act. 4, 5 y 6 - Validar números", font=("Arial", 14, "bold")).pack(pady=10)

    marco = tk.Frame(v)
    marco.pack(pady=10)

    tk.Label(marco, text="Escribe un número entero:").grid(row=0, column=0, padx=10, pady=8)
    txt_num = tk.Entry(marco, width=22)
    txt_num.grid(row=0, column=1, padx=10, pady=8)

    tk.Button(v, text="Probar menor que 10", command=hacer_menor, width=18).pack(pady=6)
    tk.Button(v, text="Probar rango (0,20)", command=hacer_rango, width=18).pack(pady=6)
    tk.Button(v, text="Limpiar intentos", command=limpiar, width=18).pack(pady=6)

    lbl_res = tk.Label(v, text="", justify="left")
    lbl_res.pack(pady=8)

    caja = tk.Text(v, width=60, height=12)
    caja.pack(pady=10)

    tk.Button(v, text="Volver", command=lambda: volver(v), width=15).pack(pady=10)

    txt_num.focus()
    v.mainloop()

if __name__ == "__main__":
    abrir()
