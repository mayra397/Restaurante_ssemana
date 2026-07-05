# main.py
from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante

def main():
    mi_restaurante = Restaurante()

    # Crear platillos y bebidas
    p1 = Platillo("Hamburguesa Artesanal", 12.50, 850)
    p2 = Platillo("Ensalada César", 8.90, 350)
    b1 = Bebida("Jugo Natural", 3.00, 400)
    b2 = Bebida("Té Helado", 2.50, 500)

    # Agregarlos al menú
    mi_restaurante.agregar_producto(p1)
    mi_restaurante.agregar_producto(p2)
    mi_restaurante.agregar_producto(b1)
    mi_restaurante.agregar_producto(b2)

    # Mostrar menú
    mi_restaurante.mostrar_menu()

if __name__ == "__main__":
    main()