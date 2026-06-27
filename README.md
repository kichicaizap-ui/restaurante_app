# Sistema de Gestión de Restaurante

## Nombre del Estudiante

**Katrin Iveth Chicaiza Paucar**

---

## Descripción

Este proyecto consiste en una aplicación básica desarrollada en Python utilizando Programación Orientada a Objetos (POO). El sistema permite registrar productos y clientes dentro de un restaurante, almacenando la información mediante objetos y organizando el código en diferentes módulos para facilitar su comprensión, mantenimiento y reutilización.

El proyecto fue desarrollado con el objetivo de aplicar identificadores descriptivos, tipos de datos básicos, listas, clases, objetos, métodos e importaciones dentro de una estructura modular.

---

## Estructura del Proyecto

```text
restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
│
└── main.py
```

### Descripción de Carpetas y Archivos

| Archivo o Carpeta | Función                                        |
| ----------------- | ---------------------------------------------- |
| modelos           | Contiene las clases principales del sistema.   |
| producto.py       | Define la clase Producto.                      |
| cliente.py        | Define la clase Cliente.                       |
| servicios         | Contiene la lógica de gestión del sistema.     |
| restaurante.py    | Administra las listas de productos y clientes. |
| main.py           | Punto de inicio de la aplicación.              |

---

## Clases Implementadas

### Producto

Representa un producto disponible en el restaurante.

**Atributos:**

* nombre
* precio
* cantidad_disponible
* disponible

**Métodos:**

* mostrar_informacion()
* **str**()

---

### Cliente

Representa un cliente registrado en el restaurante.

**Atributos:**

* nombre_completo
* edad
* cliente_frecuente

**Métodos:**

* mostrar_informacion()
* **str**()

---

### Restaurante

Administra los productos y clientes registrados.

**Atributos:**

* lista_productos
* lista_clientes

**Métodos:**

* agregar_producto()
* agregar_cliente()
* mostrar_productos()
* mostrar_clientes()

---

## Tipos de Datos Utilizados

Durante el desarrollo del proyecto se utilizaron los siguientes tipos de datos:

| Tipo de dato | Uso                           |
| ------------ | ----------------------------- |
| str          | nombre, nombre_completo       |
| int          | edad, cantidad_disponible     |
| float        | precio                        |
| bool         | disponible, cliente_frecuente |

---

## Estructuras de Datos Compuestas

La clase Restaurante utiliza listas para almacenar múltiples objetos.

```python
self.lista_productos = []
self.lista_clientes = []
```

Estas listas permiten registrar y gestionar varios productos y clientes dentro del sistema.

---

## Conceptos de Programación Orientada a Objetos Aplicados

* Clases
* Objetos
* Atributos
* Métodos
* Constructor **init**()
* Método especial **str**()
* Modularización del código
* Importación de módulos

---

## Ejecución del Programa

Para ejecutar el proyecto, ubicarse en la carpeta principal y ejecutar:

```bash
python main.py
```

---

## Salida Esperada

```text
=== PRODUCTOS REGISTRADOS ===
Pizza Familiar | $12.5
Hamburguesa Especial | $8.75

=== CLIENTES REGISTRADOS ===
Ana Morales (21 años)
Luis Romero (25 años)
```

---

## Reflexión

El uso de identificadores descriptivos permite que el código sea más fácil de leer y comprender. Además, seleccionar correctamente los tipos de datos ayuda a representar la información de manera adecuada y evita errores durante el desarrollo. Por otra parte, las listas facilitan el almacenamiento y la gestión de múltiples objetos relacionados dentro de una aplicación modular, mejorando la organización y mantenimiento del proyecto.

---

## Tecnologías Utilizadas

* Python 3
* Programación Orientada a Objetos (POO)

---
