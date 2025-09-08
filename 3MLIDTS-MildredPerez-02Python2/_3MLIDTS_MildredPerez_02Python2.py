import tkinter as ttk

ventana = ttk.Tk()
ventana.title("Practica 02 - MP")
lblNombre = ttk.Label(text="Nombre:", font=("Arial", 11), bg="#F3D0F3")
lblNombre.place(x=50, y=70)
tbNombre = ttk.Entry()
tbNombre.place(x=110, y=70)
btnAceptar = ttk.Button(text="Aceptar", font=("Arial", 12, "italic"), bg="#F27EBA")
btnAceptar.place(x=50, y=100)
btnCancelar = ttk.Button(text="Cerrar", font=("Arial", 12, "italic"), bg="#F27EBA")
btnCancelar.place(x=130, y=100)
ventana.geometry("250x220")
ventana.configure(bg="#F3D0F3")
ventana.mainloop()

