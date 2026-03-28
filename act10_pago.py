import tkinter as tk
from tkinter import messagebox

lista_pago = []

def sacar_pago(hn, ph, he, hijos):
    pago_n = hn * ph
    pago_e = he * (ph * 1.5)
    bono = hijos * 0.5
    total = pago_n + pago_e + bono
    return pago_n, pago_e, bono, total

def guardar():
    nom = txt_nom.get().strip()

    try:
        hn = float(txt_hn.get())
        ph = float(txt_ph.get())
        he = float(txt_he.get())
        hijos = int(txt_hijos.get())
    except:
        messagebox.showerror("Error", "Revisa los datos numéricos")
        return

    if nom == "":
        messagebox.showerror("Error", "Falta el nombre")
        return

    if hn < 0 or ph <= 0 or he < 0 or hijos < 0:
        messagebox.showerror("Error", "No pongas negativos")
        return

    p1, p2, bono, total = sacar_pago(hn, ph, he, hijos)

    lista_pago.append({
        "nombre": nom,
        "total": total
    })

    lbl_res.config(text="Pago normal: $" + str(round(p1, 2)) + "\nPago extra: $" + str(round(p2, 2)) + "\nBonificación: $" + str(round(bono, 2)) + "\nPago total: $" + str(round(total, 2)))

    txt_nom.delete(0, tk.END)
    txt_hn.delete(0, tk.END)
    txt_ph.delete(0, tk.END)
    txt_he.delete(0, tk.END)
    txt_hijos.delete(0, tk.END)

def ver_rep():
    caja.delete("1.0", tk.END)

    if len(lista_pago) == 0:
        caja.insert(tk.END, "No hay trabajadores guardados")
        return

    for i in range(len(lista_pago)):
        x = lista_pago[i]
        caja.insert(tk.END, str(i + 1) + ". " + x["nombre"] + " - $" + str(round(x["total"], 2)) + "\n")

def volver(v):
    v.destroy()
    import ventana
    ventana.abrir()

def abrir():
    global txt_nom, txt_hn, txt_ph, txt_he, txt_hijos, lbl_res, caja

    v = tk.Tk()
    v.title("Actividad 10")
    v.geometry("640x540")
    v.resizable(False, False)

    tk.Label(v, text="Actividad 10 - Pago de trabajadores", font=("Arial", 14, "bold")).pack(pady=10)

    marco = tk.Frame(v)
    marco.pack(pady=10)

    tk.Label(marco, text="Nombre:").grid(row=0, column=0, padx=10, pady=8)
    txt_nom = tk.Entry(marco, width=25)
    txt_nom.grid(row=0, column=1, padx=10, pady=8)

    tk.Label(marco, text="Horas normales:").grid(row=1, column=0, padx=10, pady=8)
    txt_hn = tk.Entry(marco, width=25)
    txt_hn.grid(row=1, column=1, padx=10, pady=8)

    tk.Label(marco, text="Pago por hora:").grid(row=2, column=0, padx=10, pady=8)
    txt_ph = tk.Entry(marco, width=25)
    txt_ph.grid(row=2, column=1, padx=10, pady=8)

    tk.Label(marco, text="Horas extras:").grid(row=3, column=0, padx=10, pady=8)
    txt_he = tk.Entry(marco, width=25)
    txt_he.grid(row=3, column=1, padx=10, pady=8)

    tk.Label(marco, text="Número de hijos:").grid(row=4, column=0, padx=10, pady=8)
    txt_hijos = tk.Entry(marco, width=25)
    txt_hijos.grid(row=4, column=1, padx=10, pady=8)

    tk.Button(v, text="Calcular y guardar", command=guardar, width=18).pack(pady=8)

    lbl_res = tk.Label(v, text="", justify="left")
    lbl_res.pack(pady=8)

    tk.Button(v, text="Ver reporte", command=ver_rep, width=18).pack(pady=6)

    caja = tk.Text(v, width=70, height=11)
    caja.pack(pady=10)

    tk.Button(v, text="Volver", command=lambda: volver(v), width=15).pack(pady=10)

    txt_nom.focus()
    v.mainloop()

if __name__ == "__main__":
    abrir()
