import tkinter as tk

import tkinter as tk
from tkinter import filedialog
import subprocess
#import webbrowser

RUTA_ARCHIVO_AYUDA="Ejemplo 5/Ayuda.md"

def abrirArchivo(area:tk.Text, ruta):
    area.delete("1.0","end")
    archivo = open(ruta, "r")
    contenido = archivo.read()
    area.insert("insert",contenido)

def abrirArchivoVentana(area:tk.Text):
    ruta = filedialog.askopenfilename(
        title="Seleciona archivo para abrir",
        filetypes=(("Archivos LSON","*.lson"),("Todos los archivos","*.*"))
    )

    if not ruta:
        return

    try:
        with open(ruta, encoding="utf-8") as archivo:
            contenido = archivo.read()

        area.delete("1.0", "end")
        area.insert("insert",contenido)

    except FileNotFoundError:
        print("Archivo no encontrado")


ventana = tk.Tk()

ventana.title("Menu Archivos")

ventana.columnconfigure([0,8], minsize=100)
ventana.rowconfigure([0,8], minsize=100)

ventana.configure(background="purple")

etiqueta = tk.Label(ventana, text="Ruta archivo")
etiqueta.grid(row=0,column=1)

textBox1 = tk.Entry(ventana, text="Ruta del Archivo" )
textBox1.grid(row=0,column=2)

botonAbrir = tk.Button(ventana,text="Abrir archivo", command=lambda: abrirArchivo(textArea1, textBox1.get()))
botonAbrir.grid(row=0, column=3, padx=5, pady=10)

botonAbrir2 = tk.Button(ventana,text="Abrir archivo con ventana", command=lambda: abrirArchivoVentana(textArea1))
botonAbrir2.grid(row=1, column=4, padx=5, pady=10)

textArea1 = tk.Text(ventana, height=30)
textArea1.grid(row=4, column=2, padx=10, pady=10)

botonMostrarArchivo = tk.Button(ventana, text="Mostrar Archivo Ayuda", command=lambda: subprocess.Popen([RUTA_ARCHIVO_AYUDA], shell=True))
botonMostrarArchivo.grid(row=5, column=4, pady=10)

botonSalir = tk.Button(ventana, text="Salir", command=ventana.destroy)
botonSalir.grid(row=7,column=7)

def mostrarInterfaz():
    ventana.mainloop()