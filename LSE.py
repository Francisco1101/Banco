from nodo import Nodo
import pickle # Libreria para guardar los datos

class LSE:
    def __init__(self):
        self.cabeza = None

    def agregar(self, cedula, nombre, saldo, contraseña):
        nuevo = Nodo(cedula, nombre, saldo, contraseña)
        nuevo.siguiente = self.cabeza
        self.cabeza = nuevo

    def buscar(self, cedula):
        actual = self.cabeza
        while actual:
            if str(actual.cedula) == str(cedula):
                return actual
            actual = actual.siguiente
        return None

    def eliminar(self, cedula):
        actual = self.cabeza
        anterior = None
        while actual:
            if str(actual.cedula) == str(cedula):
                if anterior:
                    anterior.siguiente = actual.siguiente
                else:
                    self.cabeza = actual.siguiente
                return True
            anterior = actual
            actual = actual.siguiente
        return False

    def actualizar(self, cedula, nueva_contraseña):
        nodo = self.buscar(cedula)
        if nodo:
            nodo.contraseña = nueva_contraseña
            return True
        return False

    def obtenerTamaño(self):
        count = 0
        actual = self.cabeza
        while actual:
            count += 1
            actual = actual.siguiente
        return count

    def verContenidoAdmin(self):
        actual = self.cabeza
        while actual:
            print(f"Cédula: {actual.cedula}, Nombre: {actual.nombre}, Saldo: {actual.saldo}, Contraseña: {actual.contraseña}")
            actual = actual.siguiente


    def guardar_en_archivo(self, nombre_archivo):
        with open(nombre_archivo, 'wb') as f:
            pickle.dump(self, f)


    def cargar_desde_archivo(nombre_archivo):
        try:
            with open(nombre_archivo, 'rb') as f:
                return pickle.load(f)
        except (FileNotFoundError, EOFError):
            return LSE()
