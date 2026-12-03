# Fundamentos de programación

Repositorio de ejercicios en Python.

## Actividad 5: Sistema multifuncional

Programa con un menú principal que integra 4 módulos:

1. Cotizador de productos: 3 productos, subtotal, IVA 16% y total.
2. Tarifas de museo: precio por edad y 25% de descuento a estudiantes de 12 a 59 años.
3. Registro diario de ventas: cantidad, total, promedio y si hubo una venta de $1,000 o más.
4. Consumo eléctrico: $2.50 por kWh más una cuota fija de $40.

Opción 0: Salir.

### Cómo ejecutarlo

1. Abrir una terminal en la carpeta del repositorio.
2. Escribir: python sistema_multifuncional.py
3. Elegir una opción del menú y seguir las instrucciones.

### Validaciones

- No acepta letras ni números negativos.
- No acepta opciones del menú que no existen.
- La lectura actual no puede ser menor que la anterior.
- Al terminar cada módulo, el programa regresa al menú.