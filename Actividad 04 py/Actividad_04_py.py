import tkinter as tk
from tkinter import messagebox

def borrar():
    tbNombre.delete(0,tk.END)
    tbApellidos.delete(0,tk.END)
    tbEdad.delete(0,tk.END)
    tbTelefono.delete(0,tk.END)
    tbEstatura.delete(0,tk.END)
    rbSeleccionGenero.set(0)

def guardar():
    nombres = tbNombre.get()
    apellidos = tbApellidos.get()
    edad = tbEdad.get()
    tel = tbTelefono.get()
    estatura = tbEstatura.get()
    genero = ""
    if rbSeleccionGenero.get()==1:
        genero="Masculino"
    elif rbSeleccionGenero.get()==2:
        genero="Femenino"
    elif rbSeleccionGenero.get()==3:
        genero="No Definido"

    datos = "Nombre : "+ nombres+"\n"+"Apellidos : "+ apellidos \
            +"\n"+"Edad : "+ edad+"\n"+"Telefono : "+ tel+"\n"+"Estatura : "+ estatura+"\n"+"Genero : "+ genero

    with open("Datos3N_13Feb26.txt","a") as archivo:
        archivo.write(datos+"\n\n")

    messagebox.showinfo("Informacion","Datos guardados correctamente\n"+datos)

ventana = tk.Tk()
ventana.configure(bg="pink")
ventana.geometry("350x550")
ventana.title("Actividad 04 - Formulario de Registro Vr. 001")

rbSeleccionGenero = tk.IntVar()

tk.Label(ventana, text="Nombre : ", font=("Segoe UI",14,"bold")).pack(padx=10, pady=8)
tbNombre = tk.Entry(ventana, width=35,justify="center")
tbNombre.pack()

tk.Label(ventana, text="Apellidos : ", font=("Segoe UI",14,"bold")).pack(padx=10, pady=8)
tbApellidos = tk.Entry(ventana, width=35,justify="center")
tbApellidos.pack()

tk.Label(ventana, text="Edad : ", font=("Segoe UI",14,"bold")).pack(padx=10, pady=8)
tbEdad = tk.Entry(ventana, width=10,justify="center")
tbEdad.pack()

tk.Label(ventana, text="Estatura : ", font=("Segoe UI",14,"bold")).pack(padx=10, pady=8)
tbEstatura = tk.Entry(ventana, width=15,justify="center")
tbEstatura.pack()

tk.Label(ventana, text="Telefono : ", font=("Segoe UI",14,"bold")).pack(padx=10, pady=8)
tbTelefono = tk.Entry(ventana, width=20,justify="center")
tbTelefono.pack()

tk.Label(ventana, text="Genero : ", font=("Segoe UI",14,"bold")).pack(padx=10, pady=8)

tk.Radiobutton(ventana, text="Masculino", variable=rbSeleccionGenero, value=1).pack()
tk.Radiobutton(ventana, text="Femenino", variable=rbSeleccionGenero, value=2).pack()
tk.Radiobutton(ventana, text="No Definido", variable=rbSeleccionGenero, value=3).pack()

tk.Button(ventana, text="Guardar", command=guardar).pack(pady=10)
tk.Button(ventana, text="Borrar", command=borrar).pack(pady=5)

ventana.mainloop()
