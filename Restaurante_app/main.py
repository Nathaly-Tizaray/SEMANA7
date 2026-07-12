from servicios.restaurante import Restaurante
from modelos.producto import Producto
from modelos.cliente import Cliente

def mostrar_menu():
    print("========================================")
    print("        SISTEMA DE RESTAURANTE")
    print("========================================")
    print("1. Registrar producto")
    print("2. Listar productos")
    print("3. Buscar producto")
    print("----------------------------------------")
    print("4. Registrar cliente")
    print("5. Listar clientes")
    print("6. Buscar cliente")
    print("----------------------------------------")
    print("7. Salir")

def main():
    restaurante = Restaurante()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre del producto: ")
            categoria = input("Categoría: ")
            precio = float(input("Precio: "))
            disponible = input("¿Disponible? (s/n): ").lower() == "s"
            try:
                producto = Producto(nombre, categoria, precio, disponible)
                restaurante.registrar_producto(producto)
                print(" Producto registrado con éxito.")
            except ValueError as e:
                print(f"Error: {e}")

        elif opcion == "2":
            print(" Lista de productos:")
            for p in restaurante.listar_productos():
                print(p)

        elif opcion == "3":
            nombre = input("Ingrese el nombre del producto a buscar: ")
            resultados = restaurante.buscar_producto(nombre)
            if resultados:
                for r in resultados:
                    print(r)
            else:
                print(" Producto no encontrado.")

        elif opcion == "4":
            id_cliente = int(input("ID del cliente: "))
            nombre = input("Nombre: ")
            correo = input("Correo: ")
            cliente = Cliente(id_cliente, nombre, correo)
            restaurante.registrar_cliente(cliente)
            print(" Cliente registrado con éxito.")

        elif opcion == "5":
            print(" Lista de clientes:")
            for c in restaurante.listar_clientes():
                print(c)

        elif opcion == "6":
            nombre = input("Ingrese el nombre del cliente a buscar: ")
            resultados = restaurante.buscar_cliente(nombre)
            if resultados:
                for r in resultados:
                    print(r)
            else:
                print(" Cliente no encontrado.")

        elif opcion == "7":
            print(" Saliendo del sistema...")
            break
        else:
            print(" Opción inválida. Intente nuevamente.")

if __name__ == "__main__":
    main()