import tkinter as tk
from tkinter import messagebox
import os


class Contacto:
    def __init__(self, nombre, numero):
        self.nombre = nombre.strip()
        self.numero = numero.strip()


class GestorContactos:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    ARCHIVO = os.path.join(BASE_DIR, "friendsContact.txt")

    def __init__(self):
        if not os.path.exists(self.ARCHIVO):
            open(self.ARCHIVO, 'w').close()

    def agregar_contacto(self, contacto: Contacto):
        """Agrega un nuevo contacto si no existe previamente"""
        if not contacto.nombre or not contacto.numero:
            raise Exception("Ambos campos deben estar llenos.")

        if not contacto.numero.isdigit():
            raise Exception("El número debe ser numérico.")

        if self.existe_contacto(contacto):
            raise Exception("El contacto ya existe.")

        with open(self.ARCHIVO, "a", encoding="utf-8") as f:
            f.write(f"{contacto.nombre}!{contacto.numero}\n")

    def existe_contacto(self, contacto: Contacto):
        """Verifica si el nombre o número ya existen"""
        with open(self.ARCHIVO, "r", encoding="utf-8") as f:
            for linea in f:
                partes = linea.strip().split("!")
                if len(partes) == 2:
                    nombre, numero = partes
                    if nombre == contacto.nombre or numero == contacto.numero:
                        return True
        return False

    def leer_contactos(self):
        """Devuelve una lista con todos los contactos"""
        if not os.path.exists(self.ARCHIVO):
            raise Exception("No se encontró el archivo de contactos.")

        contactos = []
        with open(self.ARCHIVO, "r", encoding="utf-8") as f:
            for linea in f:
                partes = linea.strip().split("!")
                if len(partes) == 2:
                    nombre, numero = partes
                    contactos.append(Contacto(nombre, numero))
        return contactos

    def actualizar_contacto(self, nombre_actual, nuevo_contacto: Contacto):
        """Actualiza un contacto basado en el nombre actual."""
        if not nuevo_contacto.nombre or not nuevo_contacto.numero:
            raise Exception("Ambos campos deben estar llenos.")

        if not nuevo_contacto.numero.isdigit():
            raise Exception("El número debe ser numérico.")

        contactos = self.leer_contactos()
        actualizado = False

        with open(self.ARCHIVO, "w", encoding="utf-8") as f:
            for c in contactos:
                if c.nombre == nombre_actual:
                    f.write(f"{nuevo_contacto.nombre}!{nuevo_contacto.numero}\n")
                    actualizado = True
                else:
                    f.write(f"{c.nombre}!{c.numero}\n")

        if not actualizado:
            raise Exception("El contacto que desea actualizar no existe.")

    def eliminar_contacto(self, nombre):
        """Elimina un contacto basado en el nombre."""
        contactos = self.leer_contactos()
        eliminado = False

        with open(self.ARCHIVO, "w", encoding="utf-8") as f:
            for c in contactos:
                if c.nombre != nombre:
                    f.write(f"{c.nombre}!{c.numero}\n")
                else:
                    eliminado = True

        if not eliminado:
            raise Exception("El contacto que desea eliminar no existe.")


class VentanaPrincipal:
    def __init__(self):
        self.gestor = GestorContactos()

        self.root = tk.Tk()
        self.root.title("Friends Contact")
        titulo = tk.Label(self.root, text="Friends Contact", font=("Arial", 18, "bold"))
        titulo.pack(pady=5)
        ancho_pantalla = self.root.winfo_screenwidth()
        alto_pantalla = self.root.winfo_screenheight()
        ancho_ventana = 450
        alto_ventana = 250
        x = (ancho_pantalla // 2) - (ancho_ventana // 2)
        y = (alto_pantalla // 2) - (alto_ventana // 2)
        self.root.geometry(f"{ancho_ventana}x{alto_ventana}+{x}+{y}")
        self.root.config(bg="#E8E8E8")
        self.root.resizable(False, False)

        self.iniciar_interfaz()

    def iniciar_interfaz(self):
        tk.Label(self.root, text="Name", bg="#E8E8E8").place(x=80, y=50)
        self.entry_nombre = tk.Entry(self.root, width=30)
        self.entry_nombre.place(x=150, y=50)

        tk.Label(self.root, text="Number", bg="#E8E8E8").place(x=80, y=100)
        self.entry_numero = tk.Entry(self.root, width=30)
        self.entry_numero.place(x=150, y=100)

        # Botones
        tk.Button(self.root, text="Create", width=10, command=self.crear_contacto).place(x=60, y=170)
        tk.Button(self.root, text="Read", width=10, command=self.mostrar_contactos).place(x=150, y=170)
        tk.Button(self.root, text="Update",width=10, command=self.actualizar_contacto).place(x=240, y=170)
        tk.Button(self.root, text="Delete", width=10, command=self.eliminar_contacto).place(x=330, y=170)
        tk.Button(self.root, text="Clean Fields", width=12, command=self.limpiar_campos).place(x=180, y=210)

    def limpiar_campos(self):
        self.entry_nombre.delete(0, tk.END)
        self.entry_numero.delete(0, tk.END)

    def crear_contacto(self):
        try:
            nombre = self.entry_nombre.get()
            numero = self.entry_numero.get()

            nuevo = Contacto(nombre, numero)
            self.gestor.agregar_contacto(nuevo)

            messagebox.showinfo("Éxito", "Contacto agregado correctamente.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def mostrar_contactos(self):
        try:
            contactos = self.gestor.leer_contactos()
            if not contactos:
                messagebox.showinfo("Información", "No hay contactos registrados.")
                return

            texto = ""
            for c in contactos:
                texto += f"Friend Name: {c.nombre}\nContact Number: {c.numero}\n\n"

            messagebox.showinfo("Lista de contactos", texto)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def actualizar_contacto(self):
        nombre_actual = self.entry_nombre.get()
        nuevo_nombre = self.entry_nombre.get()
        nuevo_numero = self.entry_numero.get()
        try:
            nuevo_contacto = Contacto(nuevo_nombre, nuevo_numero)
            self.gestor.actualizar_contacto(nombre_actual, nuevo_contacto)
            messagebox.showinfo("Exito","Contacto actualizado")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def eliminar_contacto(self):
        nombre = self.entry_nombre.get()
        try: 
            self.gestor.eliminar_contacto(nombre)
            messagebox.showinfo("Exito", "Contacto eliminado")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def mostrar(self):
        self.root.mainloop()


class Principal:
    @staticmethod
    def main():
        app = VentanaPrincipal()
        app.mostrar()

if __name__ == "__main__":
    Principal.main()
