class Producto:

    def __init__(
        self,
        nombre: str,
        precio: float,
        cantidad_disponible: int,
        disponible: bool
    ):

        # Información principal del producto

        self.nombre = nombre
        self.precio = precio

        # Cantidad disponible del producto

        self.cantidad_disponible = cantidad_disponible

        # Estado de disponibilidad

        self.disponible = disponible

    def mostrar_informacion(self) -> str:

        # Devuelve información del producto

        return (
            f"Producto: {self.nombre} | "
            f"Precio: ${self.precio} | "
            f"Cantidad: {self.cantidad_disponible}"
        )

    def __str__(self) -> str:

        # Representación en texto del producto

        return (
            f"{self.nombre} | "
            f"${self.precio}"
        )