import os
import sys

# Importamos nuestros módulos de la carpeta 'problemas'
try:
    from problemas import temperatura, inventario, navegacion, produccion, riego
except ImportError as e:
    print(f"Error al importar módulos: {e}")
    print("Asegúrate de que la carpeta 'problemas' tenga un archivo '__init__.py'.")
    sys.exit()

def limpiar_pantalla():
    """Limpia la consola según el sistema operativo."""
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_menu():
    limpiar_pantalla()
    print("="*50)
    print("   SISTEMA INTEGRADO DE SOLUCIONES MODULARES")
    print("="*50)
    print(" 1. Control de Temperatura (Edificio Inteligente)")
    print(" 2. Gestión de Inventario (Almacén/Ferretería)")
    print(" 3. Sistema de Navegación (Vehículo Autónomo)")
    print(" 4. Optimización de Producción (Fábrica)")
    print(" 5. Sistema de Riego Automatizado (Agricultura)")
    print(" 0. Salir")
    print("-" * 50)

def ejecutar_opcion(opcion):
    """Llama a la función de inicio de cada módulo."""
    if opcion == "1":
        # Se asume que en temperatura.py creaste una función iniciar()
        # que contiene la lógica de prueba que escribimos antes.
        temperatura.iniciar_simulacion()
    elif opcion == "2":
        inventario.iniciar_simulacion()
    elif opcion == "3":
        navegacion.iniciar_simulacion()
    elif opcion == "4":
        produccion.iniciar_simulacion()
    elif opcion == "5":
        riego.iniciar_simulacion()
    elif opcion == "0":
        print("\nSaliendo del sistema... ¡Buen trabajo hoy!")
        return False
    else:
        print("\n[!] Opción no válida. Intente de nuevo.")
    
    input("\nPresione Enter para volver al menú...")
    return True

def main():
    ejecutando = True
    while ejecutando:
        mostrar_menu()
        seleccion = input("Seleccione una opción (0-5): ")
        ejecutando = ejecutar_opcion(seleccion)

if __name__ == "__main__":
    main()