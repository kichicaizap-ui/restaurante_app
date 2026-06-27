class Cliente:

    def __init__(
        self,
        nombre_completo: str,
        edad: int,
        cliente_frecuente: bool
    ):

        # Información principal del cliente

        self.nombre_completo = nombre_completo

        # Edad del cliente

        self.edad = edad

        # Indica si el cliente visita frecuentemente el restaurante

        self.cliente_frecuente = cliente_frecuente

    def mostrar_informacion(self) -> str:

        # Devuelve información del cliente

        return (
            f"{self.nombre_completo} | "
            f"{self.edad} años"
        )

    def __str__(self) -> str:

        # Representación en texto del cliente

        return (
            f"{self.nombre_completo} "
            f"({self.edad} años)"
        )