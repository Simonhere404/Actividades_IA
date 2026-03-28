import tkinter as tk
import act1_sueldos
import act2_parque
import act3_tienda
import act456_validar
import act7_suma_n
import act89_sumas
import act10_pago

def abrir():
    ven = tk.Tk()
    ven.title("Menú")
    ven.geometry("980x280")
    ven.resizable(False, False)

    tk.Label(ven, text="Página principal", font=("Arial", 18, "bold")).grid(row=0, column=0, columnspan=5, pady=20)

    tk.Button(ven, text="Actividad 1 - Sueldos", width=24,
              command=lambda: [ven.destroy(), act1_sueldos.abrir()]).grid(row=1, column=0, padx=8, pady=10)

    tk.Button(ven, text="Actividad 2 - Parque", width=24,
              command=lambda: [ven.destroy(), act2_parque.abrir()]).grid(row=1, column=1, padx=8, pady=10)

    tk.Button(ven, text="Actividad 3 - Tienda", width=24,
              command=lambda: [ven.destroy(), act3_tienda.abrir()]).grid(row=1, column=2, padx=8, pady=10)

    tk.Button(ven, text="Act. 4, 5 y 6 - Validar", width=24,
              command=lambda: [ven.destroy(), act456_validar.abrir()]).grid(row=1, column=3, padx=8, pady=10)

    tk.Button(ven, text="Actividad 7 - Suma n", width=24,
              command=lambda: [ven.destroy(), act7_suma_n.abrir()]).grid(row=1, column=4, padx=8, pady=10)

    tk.Button(ven, text="Act. 8 y 9 - Sumas", width=24,
              command=lambda: [ven.destroy(), act89_sumas.abrir()]).grid(row=2, column=1, padx=8, pady=10)

    tk.Button(ven, text="Actividad 10 - Pago", width=24,
              command=lambda: [ven.destroy(), act10_pago.abrir()]).grid(row=2, column=2, padx=8, pady=10)

    tk.Button(ven, text="Salir", width=18, command=ven.destroy).grid(row=3, column=0, columnspan=5, pady=25)

    ven.mainloop()
