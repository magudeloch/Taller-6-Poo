import tkinter as tk
from tkinter import messagebox

class Agenda:
    def __init__(self):
        self.archivo = "friendsContact.txt"

    def crear(self, nombre, numero):
        try:
            f = open(self.archivo, "r")
            lineas = f.readlines()
            f.close()
        except:
            lineas = []

        for l in lineas:
            datos = l.strip().split("!")
            if len(datos) == 2:
                if datos[0] == nombre or datos[1] == numero:
                    return "ya_existe"

        f = open(self.archivo, "a")
        f.write(nombre + "!" + numero + "\n")
        f.close()
        return "ok"

    def leer(self):
        try:
            f = open(self.archivo, "r")
            lineas = f.readlines()
            f.close()
            return lineas
        except:
            return []

    def actualizar(self, nombre, nuevo_num):
        try:
            f = open(self.archivo, "r")
            lineas = f.readlines()
            f.close()
        except:
            return False

        encontro = False
        lista_nueva = []

        for l in lineas:
            datos = l.strip().split("!")
            if len(datos) == 2 and datos[0] == nombre:
                lista_nueva.append(nombre + "!" + nuevo_num + "\n")
                encontro = True
            else:
                if l.strip() != "":
                    lista_nueva.append(l)

        if encontro == True:
            f = open(self.archivo, "w")
            for item in lista_nueva:
                f.write(item)
            f.close()
            return True
        else:
            return False

    def borrar(self, nombre):
        try:
            f = open(self.archivo, "r")
            lineas = f.readlines()
            f.close()
        except:
            return False

        encontro = False
        lista_nueva = []

        for l in lineas:
            datos = l.strip().split("!")
            if len(datos) == 2 and datos[0] == nombre:
                encontro = True
            else:
                if l.strip() != "":
                    lista_nueva.append(l)

        if encontro == True:
            f = open(self.archivo, "w")
            for item in lista_nueva:
                f.write(item)
            f.close()
            return True
        else:
            return False

mi_agenda = Agenda()

def boton_create():
    nom = entry_nombre.get()
    num = entry_numero.get()

    if nom == "" or num == "":
        messagebox.showwarning("Error", "Llene los dos campos")
        return

    try:
        int(num)
    except:
        messagebox.showerror("Error", "El numero tiene que ser numerico")
        return

    res = mi_agenda.crear(nom, num)
    if res == "ok":
        messagebox.showinfo("Listo", "Contacto guardado")
        entry_nombre.delete(0, tk.END)
        entry_numero.delete(0, tk.END)
        boton_read()
    else:
        messagebox.showwarning("Aviso", "Ese nombre o numero ya existe")

def boton_read():
    caja.delete(1.0, tk.END)
    lineas = mi_agenda.leer()
    buscar = entry_nombre.get()

    if len(lineas) == 0:
        caja.insert(tk.END, "No hay contactos guardados\n")
        return

    for l in lineas:
        datos = l.strip().split("!")
        if len(datos) == 2:
            if buscar == "" or datos[0] == buscar:
                caja.insert(tk.END, "Nombre: " + datos[0] + " - Numero: " + datos[1] + "\n")
                # print("leyendo:", datos[0])

def boton_update():
    nom = entry_nombre.get()
    num = entry_numero.get()

    if nom == "" or num == "":
        messagebox.showwarning("Error", "Ponga el nombre y el nuevo numero")
        return

    try:
        int(num)
    except:
        messagebox.showerror("Error", "El numero debe ser numerico")
        return

    if mi_agenda.actualizar(nom, num) == True:
        messagebox.showinfo("Listo", "Contacto actualizado")
        entry_nombre.delete(0, tk.END)
        entry_numero.delete(0, tk.END)
        boton_read()
    else:
        messagebox.showerror("Error", "No se encontro ese contacto")

def boton_delete():
    nom = entry_nombre.get()

    if nom == "":
        messagebox.showwarning("Error", "Ponga el nombre para borrar")
        return

    if mi_agenda.borrar(nom) == True:
        messagebox.showinfo("Listo", "Contacto eliminado")
        entry_nombre.delete(0, tk.END)
        entry_numero.delete(0, tk.END)
        boton_read()
    else:
        messagebox.showerror("Error", "No se encontro el contacto")


ventana = tk.Tk()
ventana.title("Contactos CRUD")
ventana.geometry("380x350")

tk.Label(ventana, text="Nombre:").pack(pady=3)
entry_nombre = tk.Entry(ventana, width=30)
entry_nombre.pack()

tk.Label(ventana, text="Numero:").pack(pady=3)
entry_numero = tk.Entry(ventana, width=30)
entry_numero.pack()

frame_botones = tk.Frame(ventana)
frame_botones.pack(pady=12)

btn1 = tk.Button(frame_botones, text="Create", width=8, command=boton_create)
btn1.pack(side="left", padx=3)

btn2 = tk.Button(frame_botones, text="Read", width=8, command=boton_read)
btn2.pack(side="left", padx=3)

btn3 = tk.Button(frame_botones, text="Update", width=8, command=boton_update)
btn3.pack(side="left", padx=3)

btn4 = tk.Button(frame_botones, text="Delete", width=8, command=boton_delete)
btn4.pack(side="left", padx=3)

tk.Label(ventana, text="Lista de contactos:").pack()
caja = tk.Text(ventana, height=9, width=40)
caja.pack(pady=5)

ventana.mainloop()