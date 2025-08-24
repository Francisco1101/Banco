class Nodo:
    def __init__(self, cedula, nombre, saldo, contraseña, next=None):
        self.cedula = cedula
        self.nombre = nombre
        self.saldo = saldo
        self.contraseña = contraseña
        self.next = next
