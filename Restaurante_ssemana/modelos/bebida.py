# modelos/bebida.py
from modelos.producto import Producto

class Bebida(Producto):
    def __init__(self, nombre: str, precio: float, mililitros: int, disponible: bool = True):
        super().__init__(nombre, precio, disponible)  # Herencia
        self.mililitros = mililitros

    def mostrar_informacion(self) -> str:  # Polimorfismo
        estado = "Disponible" if self.disponible else "No disponible"
        return f"[Bebida]   {self.nombre} ({self.mililitros} ml) - ${self.obtener_precio():.2f} [{estado}]"