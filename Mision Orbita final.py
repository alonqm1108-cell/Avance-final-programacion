# =====================================================================
# Archivo: mision_orbita.py
# Curso: SOFT-01 Principios de Programación 1 - Sección SCV6
# Estudiante: Alonso Lopez Quesada
# Fecha: 30/11/2026       Versión: 3.0
# Descripción: Sistema integrado Misión Órbita.
# =====================================================================

# 1. CONSTANTES GLOBALES 
DESTINOS = (("Luna", 3), ("Marte", 5), ("Europa", 7))

ACTIVIDADES = (
    ("Analizar terreno", 0, 8, 0, 10),
    ("Recolectar muestra", 0, 12, 2, 20),
    ("Realizar observación", 0, 5, 0, 8),
    ("Sobrevolar la zona", 15, 3, 0, 25)
)

RECURSOS = ("combustible", "oxígeno", "energia", "provisiones")
RECURSOS_VITALES = ("oxígeno", "energía", "provisiones")
RESULTADOS = (
    "Regreso exitoso", 
    "Regreso interrumpido", 
    "Tripulación varada", 
    "No autorizada", 
    "No planificada"
)

# DESTINOS
DES_NOMBRE = 0
DES_DIAS = 1

# ACTIVIDADES
ACT_NOMBRE = 0
ACT_COMBUSTIBLE = 1
ACT_ENERGIA = 2
ACT_PROVISIONES = 3
ACT_PUNTOS = 4

# Posición de cada recurso
COMBUSTIBLE = 0
OXIGENO = 1
ENERGIA = 2
PROVISIONES = 3

# Columnas de la matriz bitacora: [numero, actividad, puntos]
BIT_NUMERO = 0
BIT_ACTIVIDAD = 1
BIT_PUNTOS = 2

# Columnas de la matriz historial: [numero, nombre, destino, resultado, puntos]
MIS_NUMERO = 0
MIS_NOMBRE = 1
MIS_DESTINO = 2
MIS_RESULTADO = 3
MIS_PUNTOS = 4

# Constantes fijas de fórmulas (definidas por el grupo según consigna)
CONSUMO_COMB_DIA = 8
CONSUMO_OXIG_TRIP = 2
CONSUMO_ENERG_DIA = 5
CONSUMO_PROV_TRIP = 2
RESERVA_COMBUSTIBLE = 10


# 2. FUNCIONES DE APOYO Y CÁLCULO
def mostrar_destinos():
    print("\nDestinos disponibles:")
    for i in range(len(DESTINOS)):
        destino = DESTINOS[i]
        print(f"{i + 1}. {destino[DES_NOMBRE]} ({destino[DES_DIAS]} días)")


def leer_recursos():
    recursos_usuario = []
    for i in range(len(RECURSOS)):
        nombre_rec = RECURSOS[i]
        cantidad = int(input(f"Cantidad disponible de {nombre_rec}: "))
        recursos_usuario.append(cantidad)
    return recursos_usuario


def calcular_requeridos(dias_viaje, tripulantes):
    combustible_req = dias_viaje * CONSUMO_COMB_DIA * 2 + RESERVA_COMBUSTIBLE
    oxigeno_req = dias_viaje * CONSUMO_OXIG_TRIP * tripulantes + 5
    energia_req = dias_viaje * CONSUMO_ENERG_DIA * 2 + 10
    provisiones_req = dias_viaje * tripulantes * CONSUMO_PROV_TRIP + 3
    
    requeridos = [combustible_req, oxigeno_req, energia_req, provisiones_req]
    return requeridos


def mostrar_resumen(nombre_mision, nombre_destino, dias_viaje, tripulantes, disponibles, requeridos):
    print(f"\nMisión: {nombre_mision}")
    print(f"Destino: {nombre_destino}")
    print(f"Duración del viaje de ida: {dias_viaje} días")
    print(f"Tripulantes: {tripulantes}")
    
    for i in range(len(RECURSOS)):
        nombre_recurso = RECURSOS[i].capitalize()
        disp = disponibles[i]
        req = requeridos[i]
        print(f"{nombre_recurso}: disponible {disp} | requerido {req}")
        
    margen_combustible = disponibles[COMBUSTIBLE] - requeridos[COMBUSTIBLE]
    print(f"Margen adicional de combustible: {margen_combustible} unidades")
    
    if margen_combustible < 10:
        print("Advertencia: el margen adicional de combustible es bajo.")


def autorizar_lanzamiento(disponibles, requeridos):
    autorizado = True
    for i in range(len(RECURSOS)):
        if disponibles[i] < requeridos[i]:
            autorizado = False
    return autorizado


def mostrar_recursos(recursos):
    print("Recursos restantes:")
    for i in range(len(RECURSOS)):
        print(f"- {RECURSOS[i].capitalize()}: {recursos[i]} unidades")


def explorar(recursos):
    print("\n=== EXPLORACIÓN ===")
    bitacora = []
    continuar_exploracion = True
    
    while continuar_exploracion:
        print("\n1. Analizar terreno")
        print("2. Recolectar muestra")
        print("3. Realizar observación")
        print("4. Sobrevolar la zona")
        print("5. Finalizar exploración")
        
        opcion = int(input("Seleccione una actividad: "))
        
        if 1 <= opcion <= 4:
            # Seleccionamos la actividad de la tupla (opcion - 1)
            act = ACTIVIDADES[opcion - 1]
            nombre_act = act[ACT_NOMBRE]
            c_comb = act[ACT_COMBUSTIBLE]
            c_energ = act[ACT_ENERGIA]
            c_prov = act[ACT_PROVISIONES]
            puntos_act = act[ACT_PUNTOS]
            
            # Verificamos si hay recursos suficientes
            if (recursos[COMBUSTIBLE] >= c_comb and 
                recursos[ENERGIA] >= c_energ and 
                recursos[PROVISIONES] >= c_prov):
                
                # Descontamos recursos
                recursos[COMBUSTIBLE] -= c_comb
                recursos[ENERGIA] -= c_energ
                recursos[PROVISIONES] -= c_prov
                
                # Agregamos a la bitácora
                num_fila = len(bitacora) + 1
                fila_bitacora = [num_fila, nombre_act, puntos_act]
                bitacora.append(fila_bitacora)
                
                print(f"Actividad realizada: {nombre_act}. Puntos obtenidos: {puntos_act}")
            else:
                print("Recursos insuficientes para realizar la actividad. La exploración finaliza.")
                continuar_exploracion = False
        elif opcion == 5:
            print("Exploración finalizada por la tripulación.")
            continuar_exploracion = False
        else:
            print("Opción no válida.")
            
    return bitacora


def contar_actividad(bitacora, nombre_actividad):
    contador = 0
    for i in range(len(bitacora)):
        fila = bitacora[i]
        if fila[BIT_ACTIVIDAD] == nombre_actividad:
            contador += 1
    return contador


def calcular_puntos(bitacora):
    acumulador = 0
    for i in range(len(bitacora)):
        fila = bitacora[i]
        acumulador += fila[BIT_PUNTOS]
    return acumulador


def mostrar_resumen_exploracion(bitacora, recursos):
    cant_actividades = len(bitacora)
    muestras = contar_actividad(bitacora, "Recolectar muestra")
    puntos_totales = calcular_puntos(bitacora)
    
    print(f"Actividades realizadas: {cant_actividades}")
    print(f"Muestras recolectadas: {muestras}")
    print(f"Puntos científicos: {puntos_totales}")
    mostrar_recursos(recursos)
    
    return puntos_totales


def obtener_puntos_actividad(fila):
    return fila[BIT_PUNTOS]


def ordenar_bitacora(bitacora):
    return sorted(bitacora, key=obtener_puntos_actividad, reverse=True)


def mostrar_reporte(mision, bitacora):
    print("\n=== REPORTE FINAL ===")
    print(f"Misión: {mision[MIS_NOMBRE]}")
    print(f"Destino: {mision[MIS_DESTINO]}")
    print(f"Resultado: {mision[MIS_RESULTADO]}")
    print(f"Puntos científicos: {mision[MIS_PUNTOS]}")
    print("Bitácora de exploración (de mayor a menor puntaje):")
    
    if len(bitacora) == 0:
        print("Sin actividades registradas.")
    else:
        bitacora_ordenada = ordenar_bitacora(bitacora)
        for i in range(len(bitacora_ordenada)):
            fila = bitacora_ordenada[i]
            print(f"#{fila[BIT_NUMERO]} {fila[BIT_ACTIVIDAD]} - {fila[BIT_PUNTOS]} puntos")


def ejecutar_mision(numero_mision):
    print("\n=== PLANIFICACIÓN ===")
    nombre_mision = input("Nombre de la misión: ")
    tripulantes = int(input("Cantidad de tripulantes: "))
    
    mostrar_destinos()
    opcion_destino = int(input("Seleccione un destino: "))
    
    if opcion_destino < 1 or opcion_destino > len(DESTINOS):
        print("Opción de destino no válida. La misión no puede planificarse.")
        mision_fila = [numero_mision, nombre_mision, "Ninguno", RESULTADOS[4], 0]
        mostrar_reporte(mision_fila, [])
        return mision_fila
        
    destino_elegido = DESTINOS[opcion_destino - 1]
    nombre_destino = destino_elegido[DES_NOMBRE]
    dias_viaje = destino_elegido[DES_DIAS]
    
    disponibles = leer_recursos()
    requeridos = calcular_requeridos(dias_viaje, tripulantes)
    
    mostrar_resumen(nombre_mision, nombre_destino, dias_viaje, tripulantes, disponibles, requeridos)
    
    autorizado = autorizar_lanzamiento(disponibles, requeridos)
    
    if not autorizado:
        print("Lanzamiento no autorizado. La misión debe ser revisada.")
        mision_fila = [numero_mision, nombre_mision, nombre_destino, RESULTADOS[3], 0]
        mostrar_reporte(mision_fila, [])
        return mision_fila
        
    print("Lanzamiento autorizado.")
    print("\n=== VIAJE DE IDA ===")
    # Descuento directo simulando el viaje de ida para grupos de 1 o 2 personas
    disponibles[COMBUSTIBLE] -= (dias_viaje * CONSUMO_COMB_DIA)
    disponibles[OXIGENO] -= (dias_viaje * CONSUMO_OXIG_TRIP * tripulantes)
    disponibles[ENERGIA] -= (dias_viaje * CONSUMO_ENERG_DIA)
    disponibles[PROVISIONES] -= (dias_viaje * tripulantes * CONSUMO_PROV_TRIP)
    
    print(f"La nave llegó a {nombre_destino} en {dias_viaje} días.")
    mostrar_recursos(disponibles)
    
    # Exploración
    bitacora = explorar(disponibles)
    puntos = mostrar_resumen_exploracion(bitacora, disponibles)
    
    # Por ahora registramos un regreso exitoso base para cerrar la simulación
    resultado_final = RESULTADOS[0] 
    
    mision_fila = [numero_mision, nombre_mision, nombre_destino, resultado_final, puntos]
    mostrar_reporte(mision_fila, bitacora)
    return mision_fila


def linea_mision(mision):
    return f"#{mision[MIS_NUMERO]} {mision[MIS_NOMBRE]} | {mision[MIS_DESTINO]} | {mision[MIS_RESULTADO]} | {mision[MIS_PUNTOS]} puntos"


def obtener_puntos_mision(mision):
    return mision[MIS_PUNTOS]


def ordenar_historial(historial):
    return sorted(historial, key=obtener_puntos_mision, reverse=True)


def mostrar_historial(historial):
    print("\n=== HISTORIAL DE MISIONES ===")
    if len(historial) == 0:
        print("No hay misiones registradas.")
    else:
        historial_ordenado = ordenar_historial(historial)
        for i in range(len(historial_ordenado)):
            print(linea_mision(historial_ordenado[i]))


def main():
    historial = []
    continuar = True
    
    while continuar:
        print("\n===== MISIÓN ÓRBITA =====")
        print("1. Planificar y ejecutar una misión")
        print("2. Ver historial de misiones")
        print("3. Salir")
        
        opcion = int(input("Seleccione una opción: "))
        
        if opcion == 1:
            num_mision = len(historial) + 1
            nueva_m_fila = ejecutar_mision(num_mision)
            historial.append(nueva_m_fila)
        elif opcion == 2:
            mostrar_historial(historial)
        elif opcion == 3:
            print("Fin del sistema Misión Órbita.")
            continuar = False
        else:
            print("Opción no válida.")

# Llamada inicial obligatoria al final del archivo
if __name__ == "__main__":
    main()
        



