import tkinter as tk
from tkinter import messagebox

lista_vis = []

def sacar_pago(edad, juegos):
    base = juegos * 50

    if edad < 10:
        desc = base * 0.25
    elif edad >= 10 and edad <= 17:
        desc = base * 0.10
    else:
        desc = 0

    total = base - desc
    return base, desc, total

def guardar():
    nombre = txt_nom.get().strip()

    try:
        edad = int(txt_edad.get())
        juegos = int(txt_juegos.get())
    except:
        messagebox.showerror("Error", "Edad y juegos deben ser números")
        return

    if nombre == "":
        messagebox.showerror("Error", "Falta el nombre")
        return

    if edad < 0 or juegos < 0:
        messagebox.showerror("Error", "No pongas negativos")
        return

    base, desc, total = sacar_pago(edad, juegos)

    lista_vis.append({
        "nombre": nombre,
        "edad": edad,
        "juegos": juegos,
        "total": total
    })

    lbl_res.config(text="Precio base: $" + str(base) + "\nDescuento: $" + str(round(desc, 2)) + "\nTotal: $" + str(round(total, 2)))

    txt_nom.delete(0, tk.END)
    txt_edad.delete(0, tk.END)
    txt_juegos.delete(0, tk.END)

def ver_total():
    total = 0
    caja.delete("1.0", tk.END)

    for x in lista_vis:
        total += x["total"]
        caja.insert(tk.END, x["nombre"] + " - $" + str(round(x["total"], 2)) + "\n")

    caja.insert(tk.END, "\nTotal recaudado: $" + str(round(total, 2)))

def volver(v):
    v.destroy()
    import ventana
    ventana.abrir()

def abrir():
    global txt_nom, txt_edad, txt_juegos, lbl_res, caja

    v = tk.Tk()
    v.title("Actividad 2")
    v.geometry("620x500")
    v.resizable(False, False)

    tk.Label(v, text="Actividad 2 - Pago en parque", font=("Arial", 14, "bold")).pack(pady=10)
    tk.Label(v, text="Cada juego cuesta 50").pack()

    marco = tk.Frame(v)
    marco.pack(pady=12)

    tk.Label(marco, text="Nombre:").grid(row=0, column=0, padx=10, pady=8)
    txt_nom = tk.Entry(marco, width=25)
    txt_nom.grid(row=0, column=1, padx=10, pady=8)

    tk.Label(marco, text="Edad:").grid(row=1, column=0, padx=10, pady=8)
    txt_edad = tk.Entry(marco, width=25)
    txt_edad.grid(row=1, column=1, padx=10, pady=8)

    tk.Label(marco, text="Cantidad de juegos:").grid(row=2, column=0, padx=10, pady=8)
    txt_juegos = tk.Entry(marco, width=25)
    txt_juegos.grid(row=2, column=1, padx=10, pady=8)

    tk.Button(v, text="Calcular y guardar", command=guardar, width=18).pack(pady=8)

    lbl_res = tk.Label(v, text="", justify="left")
    lbl_res.pack(pady=8)

    tk.Button(v, text="Ver total recaudado", command=ver_total, width=18).pack(pady=6)

    caja = tk.Text(v, width=70, height=11)
    caja.pack(pady=10)

    tk.Button(v, text="Volver", command=lambda: volver(v), width=15).pack(pady=10)

    txt_nom.focus()
    v.mainloop()

if __name__ == "__main__":
    abrir()
