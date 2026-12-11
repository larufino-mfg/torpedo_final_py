# ==========================================
# FUNCIONES DE VALIDACIÓN Y BÚSQUEDA
# ==========================================

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")


def buscar_codigo(codigo, paquetes):
    codigo_norm = codigo.strip().upper()
    for clave in paquetes:
        if clave.upper() == codigo_norm:
            return True
    return False


def obtener_clave_real(codigo, paquetes):
    codigo_norm = codigo.strip().upper()
    for clave in paquetes:
        if clave.upper() == codigo_norm:
            return clave
    return None


def validar_codigo(codigo, paquetes):
    if not codigo or codigo.strip() == "":
        return False
    if buscar_codigo(codigo, paquetes):
        return False
    return True


def validar_texto_no_vacio(texto):
    return bool(texto and texto.strip() != "")


def validar_tipo(tipo):
    return tipo.strip().lower() in ('aventura', 'relax', 'cultural')


def validar_entero_positivo(valor):
    try:
        num = int(valor)
        return num > 0
    except ValueError:
        return False


def validar_entero_no_negativo(valor):
    try:
        num = int(valor)
        return num >= 0
    except ValueError:
        return False


def validar_booleano_sn(respuesta):
    return respuesta.strip().lower() in ('s', 'n')


# ==========================================
# FUNCIONES PRINCIPALES DEL SISTEMA
# ==========================================

def cupos_tipo(tipo, paquetes, oferta):
    tipo_buscado = tipo.strip().lower()
    total_cupos = 0
    for codigo, datos in paquetes.items():
        if datos[1].lower() == tipo_buscado:
            total_cupos += oferta[codigo][1]
    print(f"El total de cupos disponibles es: {total_cupos}")


def busqueda_precio(p_min, p_max, paquetes, oferta):
    encontrados = []
    for codigo, datos_oferta in oferta.items():
        precio = datos_oferta[0]
        cupos = datos_oferta[1]
        if p_min <= precio <= p_max and cupos > 0:
            nombre_paquete = paquetes[codigo][0]
            encontrados.append(f"{nombre_paquete}--{codigo}")
    
    if encontrados:
        encontrados.sort()
        print(f"Los paquetes encontrados son: {encontrados}")
    else:
        print("No hay paquetes en ese rango de precios.")


def actualizar_precio(codigo, nuevo_precio, oferta):
    if buscar_codigo(codigo, oferta):
        clave_real = obtener_clave_real(codigo, oferta)
        oferta[clave_real][0] = nuevo_precio
        return True
    return False


def agregar_paquete(codigo, nombre, tipo, duracion_dias, incluye_vuelo, incluye_guia, ciudad_base, precio, cupos, paquetes, oferta):
    if buscar_codigo(codigo, paquetes):
        return False
    
    codigo_limpio = codigo.strip().upper()
    paquetes[codigo_limpio] = [
        nombre.strip(),
        tipo.strip().lower(),
        duracion_dias,
        incluye_vuelo,
        incluye_guia,
        ciudad_base.strip()
    ]
    oferta[codigo_limpio] = [precio, cupos]
    return True


def eliminar_paquete(codigo, paquetes, oferta):
    if buscar_codigo(codigo, paquetes):
        clave_real = obtener_clave_real(codigo, paquetes)
        del paquetes[clave_real]
        del oferta[clave_real]
        return True
    return False