# problemas/inventario.py

# Diccionario inicial que simula nuestra base de datos de la ferretería
# Cada producto tiene: [stock_actual, stock_minimo_deseado]
inventario = {
    "Cemento Gris (saco)": {"stock": 50, "min": 20},
    "Lámpara LED 12W": {"stock": 15, "min": 30},
    "Clavos 2 pulgadas (kg)": {"stock": 100, "min": 50},
    "Pintura Blanca (galón)": {"stock": 8, "min": 15}
}

def registrar_entrada(producto, cantidad):
    """Función para registrar la entrada de productos al almacén."""
    if producto in inventario:
        inventario[producto]["stock"] += cantidad
        print(f"  [ENTRADA] {cantidad} unidades de '{producto}' añadidas.")
    else:
        # Si el producto es nuevo, lo inicializamos
        inventario[producto] = {"stock": cantidad, "min": 10}
        print(f"  [NUEVO] '{producto}' registrado con {cantidad} unidades.")

def registrar_salida(producto, cantidad):
    """Función para registrar la salida de productos (ventas)."""
    if producto in inventario:
        if inventario[producto]["stock"] >= cantidad:
            inventario[producto]["stock"] -= cantidad
            print(f"  [SALIDA] {cantidad} unidades de '{producto}' retiradas.")
            return True
        else:
            print(f"  [ERROR] Stock insuficiente de '{producto}'. (Disponible: {inventario[producto]['stock']})")
            return False
    print(f"  [ERROR] El producto '{producto}' no existe en el catálogo.")
    return False

def calcular_nivel_optimo(ventas_diarias_promedio, dias_entrega_proveedor):
    """
    Procedimiento para calcular el nivel óptimo de inventario (Stock de Seguridad).
    Fórmula: (Ventas Diarias * Tiempo de Entrega) + 20% de reserva.
    """
    reserva = 1.20 # 20% de stock de seguridad
    nivel_optimo = (ventas_diarias_promedio * dias_entrega_proveedor) * reserva
    return round(nivel_optimo)

def generar_alertas():
    """Función para generar alertas cuando el stock es menor al mínimo."""
    alertas = []
    for producto, datos in inventario.items():
        if datos["stock"] < datos["min"]:
            alertas.append(f"ALERTA: '{producto}' bajo mínimos. (Actual: {datos['stock']}, Mínimo: {datos['min']})")
    return alertas

# --- Bloque de prueba ---
def iniciar_simulacion():
    print("="*40)
    print("SISTEMA DE GESTIÓN DE INVENTARIO - FERRETERÍA")
    print("="*40)

    # 1. Simulamos movimientos
    registrar_entrada("Cemento Gris (saco)", 10)
    registrar_salida("Lámpara LED 12W", 5)
    registrar_salida("Pintura Blanca (galón)", 10) # Debería dar error o alerta

    # 2. Calculamos nivel óptimo para un nuevo producto (ej. Varillas)
    # Si vendemos 5 varillas al día y el camión llega en 3 días:
    optimo_varillas = calcular_nivel_optimo(ventas_diarias_promedio=5, dias_entrega_proveedor=3)
    print(f"\n[CÁLCULO] Nivel óptimo sugerido para Varillas: {optimo_varillas} unidades.")

    # 3. Revisamos alertas de reabastecimiento
    print("\nREVISIÓN DE ESTADO CRÍTICO:")
    lista_alertas = generar_alertas()
    if lista_alertas:
        for msj in lista_alertas:
            print(f"  - {msj}")
    else:
        print("  - Todo el inventario está en niveles saludables.")
    print("="*40)

    if __name__ == "__main__":
      iniciar_simulacion()