class Restaurante:

    def __init__(self):

        # Listas para almacenar múltiples objetos

        self.lista_productos = []
        self.lista_clientes = []

    def agregar_producto(self, producto) -> None:

        # Agrega un producto a la lista de productos

        self.lista_productos.append(producto)

    def agregar_cliente(self, cliente) -> None:

        # Agrega un cliente a la lista de clientes

        self.lista_clientes.append(cliente)

    def mostrar_productos(self) -> None:

        # Recorre la lista de productos y los muestra

        for producto in self.lista_productos:
            print(producto)

    def mostrar_clientes(self) -> None:

        # Recorre la lista de clientes y los muestra

        for cliente in self.lista_clientes:
            print(cliente)