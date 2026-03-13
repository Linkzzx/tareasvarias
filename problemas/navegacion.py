# problemas/navegacion.py
import random

def leer_sensores_proximidad():
    """
    Simula la lectura de sensores de proximidad y cámaras.
    Retorna distancias en metros hacia adelante, atrás, izquierda y derecha.
    """
    # Simulamos distancias entre 0.5m y 50m
    lecturas = {
        "frontal": round(random.uniform(0.5, 50.0), 2),
        "trasera": round(random.uniform(2.0, 50.0), 2),
        "izquierda": round(random.uniform(1.0, 10.0), 2),
        "derecha": round(random.uniform(1.0, 10.0), 2)
    }
    return lecturas

def detectar_obstaculos(lecturas, umbral_seguridad=2.0):
    """
    Analiza las lecturas para identificar riesgos inminentes.
    Retorna una lista de direcciones con obstáculos peligrosos.
    """
    obstaculos = [dir for dir, dist in lecturas.items() if dist < umbral_seguridad]
    return obstaculos

def calcular_ruta_optima(destino):
    """
    Procedimiento que simula la planificación de la ruta.
    En un sistema real, aquí entraría un algoritmo como A* o Dijkstra.
    """
    print(f"  [GPS] Calculando trayectoria hacia: {destino}...")
    rutas_posibles = ["Autopista Principal", "Vía Alterna B", "Sector Comercial"]
    seleccionada = random.choice(rutas_posibles)
    print(f"  [GPS] Ruta seleccionada: {seleccionada} por menor tráfico.")
    return seleccionada

def ajustar_velocidad(condicion_trafico, obstaculos_detectados):
    """
    Procedimiento para ajustar la velocidad (km/h) según el entorno.
    """
    velocidad_base = 60 # km/h
    
    if obstaculos_detectados:
        print("  [MOTOR] ¡Obstáculo cerca! Reduciendo velocidad a 0 km/h (Frenado de emergencia).")
        return 0
    
    if condicion_trafico == "Pesado":
        velocidad_final = velocidad_base * 0.3
    elif condicion_trafico == "Moderado":
        velocidad_final = velocidad_base * 0.7
    else:
        velocidad_final = velocidad_base
        
    print(f"  [MOTOR] Velocidad ajustada a {round(velocidad_final)} km/h.")
    return velocidad_final

# --- Bloque de ejecución ---
def iniciar_simulacion():
    print("="*40)
    print("SISTEMA DE NAVEGACIÓN AUTÓNOMA V1.0")
    print("="*40)

    # 1. Planificación
    destino_usuario = "Calle Amazonas y Gaspar de Villarroel"
    ruta = calcular_ruta_optima(destino_usuario)

    # 2. Percepción del entorno
    print("\nMONITOREO EN TIEMPO REAL:")
    sensores = leer_sensores_proximidad()
    riesgos = detectar_obstaculos(sensores)
    
    for dir, dist in sensores.items():
        print(f"  • Sensor {dir}: {dist}m")

    # 3. Toma de decisiones
    print("\nACCIONES DE CONTROL:")
    trafico_actual = random.choice(["Fluido", "Moderado", "Pesado"])
    print(f"  [TRÁFICO] Estado: {trafico_actual}")
    
    velocidad = ajustar_velocidad(trafico_actual, riesgos)
    
    if not riesgos:
        print(f"  [PILOTO] Navegando con seguridad por {ruta}.")
    else:
        print(f"  [ALERTA] Maniobra de evasión activada en dirección: {riesgos}")
    print("="*40)

    if __name__ == "__main__":
      iniciar_simulacion()