# modelos/producto.py

class Producto:
    def __init__(self, nombre: str, precio_inicial: float, disponible: bool = True):
        self.nombre = nombre
        self.disponible = disponible
        self.__precio = 0.0  # Atributo encapsulado (privado)
        self.cambiar_precio(precio_inicial)

    def obtener_precio(self) -> float:
        return self.__precio

    def cambiar_precio(self, nuevo_precio: float) -> None:
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print(f"⚠️ Error: El precio para '{self.nombre}' debe ser mayor a cero.")

    def mostrar_informacion(self) -> str:
        estado = "Disponible" if self.disponible else "No disponible"
        return f"Producto: {self.nombre} | Precio: ${self.__precio:.2f} | Estado: {estado}"