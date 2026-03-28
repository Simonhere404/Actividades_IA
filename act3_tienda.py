import tkinter as tk
from tkinter import messagebox

lista_compras = []

def mes_bien(mes):
    meses = ["enero","febrero","marzo","abril","mayo","junio","julio","agosto","septiembre","octubre","noviembre","diciembre"]
    if mes.lower() in meses:
        return True
    else:
        return False

def sacar_desc(mes, imp):
    mes = mes.lower()

    if mes == "octubre":
        d = imp * 0.15
    elif mes == "diciembre":
        d = imp * 0.20
    elif mes == "julio":
        d = imp * 0.10
    else:
        d = 0

    total = imp - d
    return d, total

def guardar():
    nom = txt_nom.get().strip()
    mes = txt_mes.get().strip()

    try:
        imp = float(txt_imp.get())
    except:
        messagebox.showerror("Error", "El importe no sirve")
        return

    if nom == "":
        messagebox.showerror("Error", "Falta nombre")
        return

    if mes_bien(mes) == False:
        messagebox.showerror("Error", "Mes incorrecto")
        return

    if imp <= 0:
        messagebox.showerror("Error", "El importe debe ser mayor a 0")
        return

    d, total = sacar_desc(mes, imp)

    lista_compras.append({
        "nombre": nom,
        "mes": mes,
        "importe": imp,
        "total": total
    })

    lbl_res.config(text="Descuento: $" + str(round(d, 2)) + "\nTotal final: $" + str(round(total, 2)))

    txt_nom.delete(0, tk.END)
    txt_mes.delete(0, tk.END)
    txt_imp.delete(0, tk.END)

def ver_dia():
    caja.delete("1.0", tk.END)
    total = 0

    for c in lista_compras:
        caja.insert(tk.END, c["nombre"] + " - " + c["mes"] + " - $" + str(round(c["total"], 2)) + "\n")
        total += c["total"]

    caja.insert(tk.END, "\nTotal vendido en el día: $" + str(round(total, 2)))

def volver(v):
    v.destroy()
    import ventana
    ventana.abrir()

def abrir():
    global txt_nom, txt_mes, txt_imp, lbl_res, caja

    v = tk.Tk()
    v.title("Actividad 3")
    v.geometry("620x500")
    v.resizable(False, False)

    tk.Label(v, text="Actividad 3 - Descuentos por mes", font=("Arial", 14, "bold")).pack(pady=10)
    tk.Label(v, text="Promos: julio 10%, octubre 15%, diciembre 20%").pack()

    marco = tk.Frame(v)
    marco.pack(pady=10)

    tk.Label(marco, text="Nombre del cliente:").grid(row=0, column=0, padx=10, pady=8)
    txt_nom = tk.Entry(marco, width=25)
    txt_nom.grid(row=0, column=1, padx=10, pady=8)

    tk.Label(marco, text="Mes de compra:").grid(row=1, column=0, padx=10, pady=8)
    txt_mes = tk.Entry(marco, width=25)
    txt_mes.grid(row=1, column=1, padx=10, pady=8)

    tk.Label(marco, text="Importe:").grid(row=2, column=0, padx=10, pady=8)
    txt_imp = tk.Entry(marco, width=25)
    txt_imp.grid(row=2, column=1, padx=10, pady=8)

    tk.Button(v, text="Calcular y guardar", command=guardar, width=18).pack(pady=8)

    lbl_res = tk.Label(v, text="", justify="left")
    lbl_res.pack(pady=8)

    tk.Button(v, text="Ver total del día", command=ver_dia, width=18).pack(pady=6)

    caja = tk.Text(v, width=70, height=11)
    caja.pack(pady=10)

    tk.Button(v, text="Volver", command=lambda: volver(v), width=15).pack(pady=10)

    txt_nom.focus()
    v.mainloop()

if __name__ == "__main__":
    abrir()
