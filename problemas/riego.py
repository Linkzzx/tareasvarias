# problemas/riego.py
import random

def leer_sensores_humedad(secciones):
    """
    Función para leer datos de sensores de humedad del suelo.
    Retorna un porcentaje (0% - 100%).
    """
    # Simulamos lecturas: 20% es muy seco, 80% es muy húmedo
    return {sec: random.randint(10, 90) for sec in secciones}

def consultar_prevision_meteorologica():
    """
    Simula una consulta a una API de clima.
    Retorna la probabilidad de lluvia (0.0 a 1.0).
    """
    probabilidad_lluvia = round(random.random(), 2)
    return probabilidad_lluvia

def calcular_riego_optimo(humedad_actual, probabilidad_lluvia):
    """
    Procedimiento para calcular la cantidad de agua (litros por m2).
    Lógica: Si va a llover pronto (> 70% prob), no regamos para ahorrar.
    Si está muy seco (< 30%), regamos al máximo.
    """
    if probabilidad_lluvia > 0.7:
        return 0 # Ahorro total, la naturaleza se encarga
    
    if humedad_actual < 30:
        return 15 # Riego intenso
    elif humedad_actual < 60:
        return 8  # Riego moderado
    else:
        return 0  # Suelo suficientemente húmedo

def controlar_valvulas(seccion, cantidad_litros):
    """
    Función para controlar físicamente las válvulas de riego.
    """
    if cantidad_litros > 0:
        print(f"  [VÁLVULA]: Abriendo sección '{seccion}' para liberar {cantidad_litros}L/m2.")
    else:
        print(f"  [VÁLVULA]: Sección '{seccion}' se mantiene cerrada.")

# --- Bloque de ejecución ---
def iniciar_simulacion():
    print("="*40)
    print("SISTEMA DE RIEGO INTELIGENTE v1.0")
    print("="*40)

    # 1. Preparación del campo
    secciones_campo = ["Zona Norte (Maíz)", "Zona Sur (Tomate)", "Invernadero"]
    
    # 2. Obtención de datos externos
    prevision_lluvia = consultar_prevision_meteorologica()
    print(f"PRONÓSTICO: Probabilidad de lluvia para hoy: {prevision_lluvia * 100}%")
    print("-" * 40)

    # 3. Procesamiento por sección
    lecturas_suelo = leer_sensores_humedad(secciones_campo)
    
    for seccion, humedad in lecturas_suelo.items():
        print(f"ANALIZANDO {seccion}:")
        print(f"  • Humedad actual: {humedad}%")
        
        litros = calcular_riego_optimo(humedad, prevision_lluvia)
        controlar_valvulas(seccion, litros)
        print("-" * 20)

    print("="*40)

    if __name__ == "__main__":
      iniciar_simulacion()