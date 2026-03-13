# problemas/produccion.py
import random

# Simulación de las máquinas de la fábrica
maquinas = {
    "Troqueladora A": {"estado": "Operativa", "horas_uso": 120, "limite_mantenimiento": 150},
    "Soldadora Robotizada": {"estado": "Operativa", "horas_uso": 45, "limite_mantenimiento": 100},
    "Ensambladora C": {"estado": "Falla Crítica", "horas_uso": 190, "limite_mantenimiento": 200},
    "Empaquetadora": {"estado": "Operativa", "horas_uso": 10, "limite_mantenimiento": 300}
}

def monitorear_estado_maquinas():
    """Función para monitorear el estado actual de cada máquina."""
    print("  [MONITOR] Escaneando sensores de hardware...")
    estados = {m: datos["estado"] for m, datos in maquinas.items()}
    return estados

def planificar_mantenimiento():
    """
    Procedimiento para identificar máquinas que necesitan servicio técnico.
    Lógica: Si el uso supera el 80% del límite, se programa mantenimiento.
    """
    programacion = []
    for m, datos in maquinas.items():
        porcentaje_uso = (datos["horas_uso"] / datos["limite_mantenimiento"]) * 100
        if porcentaje_uso >= 80 or datos["estado"] == "Falla Crítica":
            programacion.append(m)
    return programacion

def analizar_rendimiento(piezas_producidas, meta_objetivo):
    """
    Función para analizar la eficiencia de la producción.
    Retorna el porcentaje de eficiencia.
    """
    if meta_objetivo == 0: return 0
    eficiencia = (piezas_producidas / meta_objetivo) * 100
    return round(eficiencia, 2)

def ajustar_programacion_demanda(demanda_unidades):
    """
    Procedimiento para ajustar los turnos según la demanda del mercado.
    """
    if demanda_unidades > 1000:
        return "Turnos Triple (24/7) - Máxima Capacidad."
    elif demanda_unidades > 500:
        return "Turnos Dobles - Capacidad Moderada."
    else:
        return "Turno Único - Modo Ahorro."

# --- Bloque de ejecución ---
def iniciar_simulacion():
    print("="*40)
    print("SISTEMA DE OPTIMIZACIÓN DE FÁBRICA v2.0")
    print("="*40)

    # 1. Monitoreo
    reporte_estados = monitorear_estado_maquinas()
    print(f"  • Estado de planta: {reporte_estados}")

    # 2. Mantenimiento Preventivo
    a_reparar = planificar_mantenimiento()
    print("\n[MANTENIMIENTO]:")
    if a_reparar:
        for m in a_reparar:
            print(f"  ⚠️  Programar revisión para: {m}")
    else:
        print("  ✅ No hay mantenimientos urgentes.")

    # 3. Análisis de Rendimiento
    meta = 1000
    producido = random.randint(700, 1100)
    eficiencia_total = analizar_rendimiento(producido, meta)
    print(f"\n[RENDIMIENTO]:")
    print(f"  • Meta: {meta} unidades | Real: {producido} unidades")
    print(f"  • Eficiencia de producción: {eficiencia_total}%")

    # 4. Ajuste por Demanda
    demanda_actual = 1200 # Ejemplo de alta demanda
    estrategia = ajustar_programacion_demanda(demanda_actual)
    print(f"\n[ESTRATEGIA]:")
    print(f"  • Demanda proyectada: {demanda_actual} unidades")
    print(f"  • Plan de acción: {estrategia}")
    print("="*40)

    if __name__ == "__main__":
      iniciar_simulacion()