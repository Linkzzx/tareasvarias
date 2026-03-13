import random

def leer_sensores_temperatura(zonas):
    """Simula la lectura de datos de sensores para N zonas."""
    return {zona: round(random.uniform(15.0, 30.0), 1) for zona in zonas}

def calcular_temperatura_optima(hora, ocupacion, clima_externo):
    """
    Calcula la temperatura ideal basada en variables externas.
    - Si no hay ocupación: 18°C (Ahorro).
    - Horario laboral (8-18h) con gente: 22.5°C.
    - Fuera de horario con gente: 21.0°C.
    """
    if not ocupacion:
        return 18.0
    
    if 8 <= hora <= 18:
        return 22.5
    else:
        return 21.0

def ajustar_sistema(zona, temp_actual, temp_objetivo):
    """Procedimiento que simula el envío de señales al hardware."""
    diferencia = temp_objetivo - temp_actual
    if abs(diferencia) < 0.5:
        print(f"  └─ [{zona}]: {temp_actual}°C -> Estable. Sistema en reposo.")
    elif diferencia > 0:
        print(f"  └─ [{zona}]: {temp_actual}°C -> Calentando a {temp_objetivo}°C.")
    else:
        print(f"  └─ [{zona}]: {temp_actual}°C -> Enfriando a {temp_objetivo}°C.")

def analizar_consumo(lecturas_iniciales, temp_objetivo):
    """Calcula el esfuerzo energético necesario para llegar al objetivo."""
    # Sumamos la diferencia absoluta de grados que el sistema debe mover
    esfuerzo = sum(abs(temp_objetivo - t) for t in lecturas_iniciales.values())
    consumo_kwh = esfuerzo * 0.75 # Factor de consumo simulado
    return round(consumo_kwh, 2)

# --- Bloque de ejecución principal ---
def iniciar_simulacion():
    # 1. Generamos un escenario aleatorio
    hora_actual = random.randint(0, 23)
    hay_gente = random.choice([True, False])
    clima = random.choice(["Soleado", "Lluvioso", "Nevando", "Nublado"])
    zonas_edificio = ["Oficina Norte", "Pasillos", "Sala de Juntas"]

    # 2. Obtenemos datos y calculamos objetivo
    temperaturas_actuales = leer_sensores_temperatura(zonas_edificio)
    temp_ideal = calcular_temperatura_optima(hora_actual, hay_gente, clima)

    # 3. Reporte de situación
    print("="*40)
    print("SISTEMA DE CONTROL TÉRMICO INTELIGENTE")
    print("="*40)
    print(f"CONTEXTO:")
    print(f"  • Hora: {hora_actual:02d}:00")
    print(f"  • Ocupación: {'Sí' if hay_gente else 'No'}")
    print(f"  • Clima Externo: {clima}")
    print(f"  • Objetivo: {temp_ideal}°C")
    print("-"*40)
    
    # 4. Ejecución de ajustes
    print("ACCIONES DE LAS ZONAS:")
    for zona, temp in temperaturas_actuales.items():
        ajustar_sistema(zona, temp, temp_ideal)
    
    # 5. Análisis final
    consumo = analizar_consumo(temperaturas_actuales, temp_ideal)
    print("-"*40)
    print(f"ANÁLISIS DE EFICIENCIA:")
    print(f"Energía estimada para el ajuste: {consumo} kWh")
    print("="*40)

    if __name__ == "__main__":
      iniciar_simulacion()