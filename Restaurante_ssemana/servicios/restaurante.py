# servicios/restaurante.py

class Restaurante:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto) -> None:
        self.productos.append(producto)

    def mostrar_menu(self) -> None:
        print("\n" + "="*25 + " MENÚ DEL RESTAURANTE " + "="*25)
        for producto in self.productos:
            print(producto.mostrar_informacion())
        print("="*72 + "\n")