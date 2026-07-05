# modelos/platillo.py
from modelos.producto import Producto

class Platillo(Producto):
    def __init__(self, nombre: str, precio: float, calorias: int, disponible: bool = True):
        super().__init__(nombre, precio, disponible)  # Herencia
        self.calorias = calorias

    def mostrar_informacion(self) -> str:  # Polimorfismo
        estado = "Disponible" if self.disponible else "No disponible"
        return f"[Platillo] {self.nombre} ({self.calorias} kcal) - ${self.obtener_precio():.2f} [{estado}]"