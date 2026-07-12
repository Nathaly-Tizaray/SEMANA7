# Sistema de Gestión de Restaurante
**Autor:** Nathaly Lisbeth Tinizaray Abad

## Descripción
Aplicación modular en Python que permite registrar y administrar productos y clientes de un restaurante, utilizando Programación Orientada a Objetos y decoradores como `@property` y `@dataclass`.

##  Estructura
- **modelos/producto.py** → Clase `Producto` con validaciones y propiedades.
- **modelos/cliente.py** → Clase `Cliente` con `@dataclass`.
- **servicios/restaurante.py** → Clase `Restaurante` para administrar listas.
- **main.py** → Menú interactivo para registrar, listar y buscar.
´´´text
restaurante_app/
├── modelos/
│   ├── init.py
│   ├── producto.py      # Clase Producto con validaciones y propiedades
│   └── cliente.py       # Clase Cliente con @dataclass
├── servicios/
│   ├── init.py
│   └── restaurante.py   # Clase Restaurante: administra listas
└── main.py              # Menú interactivo y punto de arranque


---

## ⚙️ Funcionalidades
- **[Registrar producto](ca://s?q=Registrar_producto)** con validaciones:
  - Nombre y categoría no vacíos.
  - Precio mayor que cero.
- **[Listar productos](ca://s?q=Listar_productos)** mostrando información legible.
- **[Buscar producto](ca://s?q=Buscar_producto)** por nombre exacto.
- **[Registrar cliente](ca://s?q=Registrar_cliente)** con datos básicos (ID, nombre, correo).
- **[Listar clientes](ca://s?q=Listar_clientes)** en formato organizado.
- **[Buscar cliente](ca://s?q=Buscar_cliente)** por nombre.
- Menú interactivo que mantiene el sistema en ejecución hasta seleccionar **Salir**.

---

## ▶️ Ejemplo de ejecución

```text
========================================
        SISTEMA DE RESTAURANTE
========================================
1. Registrar producto
2. Listar productos
3. Buscar producto
----------------------------------------
4. Registrar cliente
5. Listar clientes
6. Buscar cliente
----------------------------------------
7. Salir
Seleccione una opción: 1

Nombre del producto: Ceviche de camarón
Categoría: Mariscos
Precio: 8.50
¿Disponible? (s/n): s
 Producto registrado con éxito.

Seleccione una opción: 2
Lista de productos:
Ceviche de camarón (Mariscos) - $8.50 | Disponible
```

##  Funcionalidades
- Registrar, listar y buscar productos.
- Registrar, listar y buscar clientes.
- Validaciones básicas en atributos de producto.
- Menú interactivo con opciones claras.

# Tecnologías utilizadas
Python 3.x

Decoradores @property, @setter, @dataclass

Arquitectura modular con paquetes y submódulos

##  Ejecución
```bash
python main.py