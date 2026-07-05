# 🍔 Proyecto: Menú de Restaurante (POO en Python)

**Estudiante:** Mayra 👩‍💻  
**Fecha:** Julio 2026  

Este es un proyecto desarrollado en Python aplicando **Programación Orientada a Objetos (POO)**. El programa permite crear platillos y bebidas con sus respectivos precios, calorías y tamaños, agregarlos al menú del restaurante y mostrarlos de forma limpia y ordenada en la terminal.

---

## 📁 Estructura del Proyecto

El código quedó organizado de forma modular con la siguiente estructura exacta de carpetas:

```text
Restaurante_ssemana/
│
├── modelos/              # Contiene las clases de los productos
│   ├── __init__.py
│   ├── producto.py       # Clase padre (Molde general)
│   ├── platillo.py       # Clase para comidas (Calorías)
│   └── bebida.py         # Clase para líquidos (Mililitros)
│
├── servicios/            # Contiene la lógica del negocio
│   ├── __init__.py
│   └── restaurante.py    # Gestiona la lista y muestra el menú
│
└── main.py               # Archivo principal que arranca el programa
