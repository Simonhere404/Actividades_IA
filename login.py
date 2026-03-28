import tkinter as tk
from tkinter import messagebox
import ventana

usuario_bueno = "admin"
contra_buena = "1234"

def entrar():
    usuario = txt_user.get().strip()
    contra = txt_pass.get().strip()

    if usuario == usuario_bueno and contra == contra_buena:
        raiz.destroy()
        ventana.abrir()
    else:
        lbl_msj.config(text="Usuario o contraseña incorrectos")

raiz = tk.Tk()
raiz.title("Login")
raiz.geometry("300x160")
raiz.resizable(False, False)

tk.Label(raiz, text="Usuario:").grid(row=0, column=0, padx=10, pady=10)
txt_user = tk.Entry(raiz)
txt_user.grid(row=0, column=1, padx=10, pady=10)

tk.Label(raiz, text="Contraseña:").grid(row=1, column=0, padx=10, pady=10)
txt_pass = tk.Entry(raiz, show="*")
txt_pass.grid(row=1, column=1, padx=10, pady=10)

btn_entrar = tk.Button(raiz, text="Entrar", command=entrar, width=15)
btn_entrar.grid(row=2, column=0, columnspan=2, pady=10)

lbl_msj = tk.Label(raiz, text="", fg="red")
lbl_msj.grid(row=3, column=0, columnspan=2)

raiz.bind("<Return>", lambda e: entrar())
txt_user.focus()
raiz.mainloop()
