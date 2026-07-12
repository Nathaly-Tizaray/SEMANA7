class Producto:
    def __init__(self, nombre: str, categoria: str, precio: float, disponible: bool = True):
        self._nombre = nombre
        self._categoria = categoria
        self._precio = precio
        self._disponible = disponible

    # --- Propiedades con validaciones ---
    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        if not valor.strip():
            raise ValueError("El nombre del producto no puede estar vacío.")
        self._nombre = valor

    @property
    def categoria(self):
        return self._categoria

    @categoria.setter
    def categoria(self, valor):
        if not valor.strip():
            raise ValueError("La categoría no puede estar vacía.")
        self._categoria = valor

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, valor):
        if valor <= 0:
            raise ValueError("El precio debe ser mayor que cero.")
        self._precio = valor

    @property
    def disponible(self):
        return self._disponible

    @disponible.setter
    def disponible(self, valor: bool):
        self._disponible = valor

    def mostrar_informacion(self):
        estado = "Disponible" if self._disponible else "No disponible"
        return f"{self._nombre} ({self._categoria}) - ${self._precio:.2f} | {estado}"
