import tkinter as tk
from tkinter import messagebox

lista_trab = []

def sacar_aumento(sueldo):
    if sueldo < 4000:
        por = 0.15
    elif sueldo <= 7000:
        por = 0.10
    else:
        por = 0.08

    aumento = sueldo * por
    nuevo = sueldo + aumento
    return aumento, nuevo

def guardar():
    nombre = txt_nom.get().strip()

    try:
        sueldo = float(txt_sueldo.get())
    except:
        messagebox.showerror("Error", "Escribe bien el sueldo")
        return

    if nombre == "":
        messagebox.showerror("Error", "Falta el nombre")
        return

    if sueldo <= 0:
        messagebox.showerror("Error", "El sueldo debe ser mayor a 0")
        return

    aumento, nuevo = sacar_aumento(sueldo)

    datos = {
        "nombre": nombre,
        "sueldo": sueldo,
        "nuevo": nuevo
    }
    lista_trab.append(datos)

    lbl_res.config(text="Aumento: $" + str(round(aumento, 2)) + "\nNuevo sueldo: $" + str(round(nuevo, 2)))

    txt_nom.delete(0, tk.END)
    txt_sueldo.delete(0, tk.END)
    txt_nom.focus()

def ver_historial():
    caja.delete("1.0", tk.END)

    if len(lista_trab) == 0:
        caja.insert(tk.END, "No hay trabajadores guardados")
        return

    for i in range(len(lista_trab)):
        t = lista_trab[i]
        linea = str(i + 1) + ". " + t["nombre"] + "  sueldo: $" + str(t["sueldo"]) + "  nuevo: $" + str(round(t["nuevo"], 2)) + "\n"
        caja.insert(tk.END, linea)

def volver(v):
    v.destroy()
    import ventana
    ventana.abrir()

def abrir():
    global txt_nom, txt_sueldo, lbl_res, caja

    v = tk.Tk()
    v.title("Actividad 1")
    v.geometry("600x470")
    v.resizable(False, False)

    tk.Label(v, text="Actividad 1 - Aumento de sueldos", font=("Arial", 14, "bold")).pack(pady=10)

    marco = tk.Frame(v)
    marco.pack(pady=10)

    tk.Label(marco, text="Nombre del trabajador:").grid(row=0, column=0, padx=10, pady=8)
    txt_nom = tk.Entry(marco, width=25)
    txt_nom.grid(row=0, column=1, padx=10, pady=8)

    tk.Label(marco, text="Sueldo básico:").grid(row=1, column=0, padx=10, pady=8)
    txt_sueldo = tk.Entry(marco, width=25)
    txt_sueldo.grid(row=1, column=1, padx=10, pady=8)

    tk.Button(v, text="Calcular y guardar", command=guardar, width=18).pack(pady=8)

    lbl_res = tk.Label(v, text="", justify="left")
    lbl_res.pack(pady=8)

    tk.Button(v, text="Ver historial", command=ver_historial, width=18).pack(pady=5)

    caja = tk.Text(v, width=68, height=12)
    caja.pack(pady=10)

    tk.Button(v, text="Volver", command=lambda: volver(v), width=15).pack(pady=10)

    txt_nom.focus()
    v.mainloop()

if __name__ == "__main__":
    abrir()
