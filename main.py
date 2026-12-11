import funciones as fn

def main():
    paquetes = {
        'TW001': ['Caribe Express', 'relax', 7, True, False, 'Santiago'],
        'TW002': ['Aventura Patagonia', 'aventura', 10, False, True, 'Puerto Montt'],
        'TW003': ['Europa Cultural', 'cultural', 15, True, True, 'Santiago'],
        'TW004': ['Altiplano Trek', 'aventura', 8, False, True, 'Arica'],
        'TW005': ['Playa Relax', 'relax', 5, True, False, 'La Serena'],
        'TW006': ['Santiago Histórico', 'cultural', 3, False, True, 'Santiago']
    }

    oferta = {
        'TW001': [850000, 20],
        'TW002': [620000, 12],
        'TW003': [2990000, 0],
        'TW004': [480000, 8],
        'TW005': [390000, 15],
        'TW006': [180000, 25]
    }

    opcion = 0
    while opcion != 6:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Cupos por tipo de paquete")
        print("2. Búsqueda de paquetes por rango de precio")
        print("3. Actualizar precio de paquete")
        print("4. Agregar paquete")
        print("5. Eliminar paquete")
        print("6. Salir")
        print("=====================================")

        opcion = fn.leer_opcion()

        if opcion == 1:
            tipo = input("Ingrese tipo de paquete a consultar: ")
            fn.cupos_tipo(tipo, paquetes, oferta)

        elif opcion == 2:
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    if p_min < 0 or p_max < 0 or p_min > p_max:
                        print("El precio mínimo y máximo deben ser mayores o iguales a cero, y el mínimo menor o igual al máximo.")
                    else:
                        break
                except ValueError:
                    print("Debe ingresar valores enteros")
            fn.busqueda_precio(p_min, p_max, paquetes, oferta)

        elif opcion == 3:
            continuar = 's'
            while continuar.lower() == 's':
                codigo = input("Ingrese código del paquete: ")
                while True:
                    nuevo_precio_str = input("Ingrese nuevo precio: ")
                    if fn.validar_entero_positivo(nuevo_precio_str):
                        nuevo_precio = int(nuevo_precio_str)
                        break
                    else:
                        print("El precio debe ser un número entero positivo.")
                
                if fn.actualizar_precio(codigo, nuevo_precio, oferta):
                    print("Precio actualizado")
                else:
                    print("El código no existe")
                
                continuar = input("¿Desea actualizar otro precio (s/n)?: ").strip()

        elif opcion == 4:
            codigo = input("Ingrese código del paquete: ")
            nombre = input("Ingrese nombre del paquete: ")
            tipo = input("Ingrese tipo (aventura/relax/cultural): ")
            duracion_str = input("Ingrese duración (días): ")
            vuelo_str = input("¿Incluye vuelo? (s/n): ")
            guia_str = input("¿Incluye guía turístico? (s/n): ")
            ciudad_base = input("Ingrese ciudad base: ")
            precio_str = input("Ingrese precio: ")
            cupos_str = input("Ingrese cupos: ")

            if not fn.validar_codigo(codigo, paquetes):
                print("Error: El código está vacío o ya existe en el sistema.")
            elif not fn.validar_texto_no_vacio(nombre):
                print("Error: El nombre no puede estar vacío.")
            elif not fn.validar_tipo(tipo):
                print("Error: El tipo debe ser 'aventura', 'relax' o 'cultural'.")
            elif not fn.validar_entero_positivo(duracion_str):
                print("Error: La duración debe ser un número entero mayor que cero.")
            elif not fn.validar_booleano_sn(vuelo_str):
                print("Error: El campo incluye vuelo debe ser 's' o 'n'.")
            elif not fn.validar_booleano_sn(guia_str):
                print("Error: El campo incluye guía debe ser 's' o 'n'.")
            elif not fn.validar_texto_no_vacio(ciudad_base):
                print("Error: La ciudad base no puede estar vacía.")
            elif not fn.validar_entero_positivo(precio_str):
                print("Error: El precio debe ser un número entero mayor que cero.")
            elif not fn.validar_entero_no_negativo(cupos_str):
                print("Error: Los cupos deben ser un número entero mayor o igual a cero.")
            else:
                duracion_dias = int(duracion_str)
                incluye_vuelo = (vuelo_str.strip().lower() == 's')
                incluye_guia = (guia_str.strip().lower() == 's')
                precio = int(precio_str)
                cupos = int(cupos_str)

                if fn.agregar_paquete(codigo, nombre, tipo, duracion_dias, incluye_vuelo, incluye_guia, ciudad_base, precio, cupos, paquetes, oferta):
                    print("Paquete agregado")
                else:
                    print("El código ya existe")

        elif opcion == 5:
            codigo = input("Ingrese código del paquete a eliminar: ")
            if fn.eliminar_paquete(codigo, paquetes, oferta):
                print("Paquete eliminado")
            else:
                print("El código no existe")

        elif opcion == 6:
            print("Programa finalizado.")


if __name__ == "__main__":
    main()