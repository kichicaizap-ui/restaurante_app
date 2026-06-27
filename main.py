from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():

    # CREACIÓN DE OBJETOS PRODUCTO

    producto_pizza = Producto(
        "Pizza Familiar",
        12.50,
        15,
        True
    )

    producto_hamburguesa = Producto(
        "Hamburguesa Especial",
        8.75,
        20,
        True
    )

    # CREACIÓN DE OBJETOS CLIENTE

    cliente_ana = Cliente(
        "Ana Morales",
        21,
        True
    )

    cliente_luis = Cliente(
        "Luis Romero",
        25,
        False
    )

    # Creación del restaurante

    restaurante = Restaurante()

    # Registro de productos

    restaurante.agregar_producto(producto_pizza)
    restaurante.agregar_producto(producto_hamburguesa)

    # Registro de clientes

    restaurante.agregar_cliente(cliente_ana)
    restaurante.agregar_cliente(cliente_luis)

    # Mostrar información almacenada

    print("=== PRODUCTOS REGISTRADOS ===")
    restaurante.mostrar_productos()

    print("\n=== CLIENTES REGISTRADOS ===")
    restaurante.mostrar_clientes()


# Punto de inicio del programa

if __name__ == "__main__":
    main()