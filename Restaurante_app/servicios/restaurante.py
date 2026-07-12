from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self):
        self.productos = []
        self.clientes = []

    # --- Métodos para productos ---
    def registrar_producto(self, producto: Producto):
        self.productos.append(producto)

    def listar_productos(self):
        return [p.mostrar_informacion() for p in self.productos]

    def buscar_producto(self, nombre: str):
        return [p.mostrar_informacion() for p in self.productos if p.nombre.lower() == nombre.lower()]

    # --- Métodos para clientes ---
    def registrar_cliente(self, cliente: Cliente):
        self.clientes.append(cliente)

    def listar_clientes(self):
        return [f"{c.id_cliente} - {c.nombre} ({c.correo})" for c in self.clientes]

    def buscar_cliente(self, nombre: str):
        return [f"{c.id_cliente} - {c.nombre} ({c.correo})" for c in self.clientes if c.nombre.lower() == nombre.lower()]
