def mostrar_menu():
    print("=====================================")
    print("   SISTEMA MULTIFUNCIONAL")
    print("=====================================")
    print("1. Cotizador de productos")
    print("2. Sistema de tarifas de museo")
    print("3. Registro diario de ventas")
    print("4. Calculadora de consumo eléctrico")
    print("")
    print("0. Salir")
    print("=====================================")


def leer_numero(mensaje):
    while True:
        texto = input(mensaje)
        try:
            numero = float(texto)
        except ValueError:
            print("Dato inválido, escribe un número.")
            continue
        if numero < 0:
            print("No se aceptan números negativos.")
            continue
        return numero


def cotizador():
    nombre1 = input("Nombre del primer producto: ")
    precio1 = leer_numero("Precio del primer producto: ")
    cantidad1 = int(leer_numero("Cantidad del primer producto: "))
    nombre2 = input("Nombre del segundo producto: ")
    precio2 = leer_numero("Precio del segundo producto: ")
    cantidad2 = int(leer_numero("Cantidad del segundo producto: "))
    nombre3 = input("Nombre del tercer producto: ")
    precio3 = leer_numero("Precio del tercer producto: ")
    cantidad3 = int(leer_numero("Cantidad del tercer producto: "))

    subtotal1 = precio1 * cantidad1
    subtotal2 = precio2 * cantidad2
    subtotal3 = precio3 * cantidad3
    subtotal = subtotal1 + subtotal2 + subtotal3
    iva = subtotal * 0.16
    total = subtotal + iva

    print()
    print(f"Subtotal de {nombre1}: ${subtotal1:,.2f}")
    print(f"Subtotal de {nombre2}: ${subtotal2:,.2f}")
    print(f"Subtotal de {nombre3}: ${subtotal3:,.2f}")
    print(f"Subtotal general: ${subtotal:,.2f}")
    print(f"IVA (16%): ${iva:,.2f}")
    print(f"Total a pagar: ${total:,.2f}")


def tarifas_museo():
    edad = int(leer_numero("Edad del visitante: "))
    while True:
        estudiante = input("¿Es estudiante? (si/no): ").strip().lower()
        if estudiante in ("si", "sí", "no"):
            break
        print("Respuesta inválida, escribe si o no.")

    if edad < 12:
        precio = 40
    elif edad <= 59:
        precio = 100
    else:
        precio = 60

    descuento = 0
    if estudiante in ("si", "sí") and 12 <= edad <= 59:
        descuento = precio * 0.25
    total = precio - descuento

    print()
    print(f"Tarifa original: ${precio:,.2f}")
    print(f"Descuento: ${descuento:,.2f}")
    print(f"Total a pagar: ${total:,.2f}")


def registro_ventas():
    cantidad = 0
    total = 0
    venta_grande = False
    while True:
        importe = leer_numero("Importe de la venta (0 para terminar): ")
        if importe == 0:
            break
        cantidad = cantidad + 1
        total = total + importe
        if importe >= 1000:
            venta_grande = True

    print()
    print("Cantidad de ventas:", cantidad)
    print(f"Total vendido: ${total:,.2f}")
    if cantidad > 0:
        promedio = total / cantidad
        print(f"Promedio por venta: ${promedio:,.2f}")
    else:
        print("Promedio por venta: no existe un promedio calculable")
    if venta_grande:
        print("Venta de $1,000 o más: Sí")
    else:
        print("Venta de $1,000 o más: No")


def consumo_electrico():
    anterior = leer_numero("Lectura anterior (kWh): ")
    while True:
        actual = leer_numero("Lectura actual (kWh): ")
        if actual >= anterior:
            break
        print("La lectura actual no puede ser menor que la anterior.")

    consumo = actual - anterior
    costo_consumo = consumo * 2.50
    cuota_fija = 40
    total = costo_consumo + cuota_fija

    print()
    print("Lectura anterior:", anterior, "kWh")
    print("Lectura actual:", actual, "kWh")
    print("Consumo:", consumo, "kWh")
    print(f"Costo del consumo: ${costo_consumo:,.2f}")
    print(f"Cuota fija: ${cuota_fija:,.2f}")
    print(f"Total a pagar: ${total:,.2f}")


def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            cotizador()
        elif opcion == "2":
            tarifas_museo()
        elif opcion == "3":
            registro_ventas()
        elif opcion == "4":
            consumo_electrico()
        elif opcion == "0":
            print("Gracias, hasta luego")
            break
        else:
            print("Opción no válida, intenta de nuevo")


main()