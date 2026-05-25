'''
En este módulo se define la función main(), que es el punto de entrada de la aplicación.
Aquí se configuran los parámetros del simulador, se crean las estructuras compartidas (cola de llamadas, estadísticas, eventos), 
se generan las llamadas, se lanzan los agentes y se espera a que se procesen todas las llamadas antes de mostrar las estadísticas finales.
Como tal Orquesta todo, conecta los módulos y ejecuta la simulación.
'''

import time
import threading
from concurrent.cola_llamadas import ColaLlamadas
from concurrent.estadisticas import Estadisticas
from concurrent.gestor_agentes import GestorAgentes
from utils.generador_datos import GeneradorLlamadas

def main():
    #1. Configuración
    NUM_AGENTES = 3
    NUM_LLAMADAS = 15

    #2. Crear estructuras compartidas
    cola = ColaLlamadas()
    estadisticas = Estadisticas()
    evento_fin = threading.Event()

    #3. Generar llamadas y encolarlas
    llamadas = GeneradorLlamadas.generar_llamadas(NUM_LLAMADAS)
    for llamada in llamadas:
        cola.agregar(llamada)
    print(f"[Main] {len(llamadas)} llamadas generadas y agregadas a la cola")

    #4. Lanzar gestor de agentes con ThreadPoolExecutor
    gestor = GestorAgentes(NUM_AGENTES, cola, estadisticas, evento_fin)
    gestor.iniciar()

    #5. Esperar a que se procesen todas las llamadas
    print("[Main] Esperando a que se terminen de atender todas las llamadas...")
    cola.esperar_vacio()   # Bloquea hasta que la cola esté vacía y task_done se llame

    #6. Terminar agentes
    gestor.detener(timeout=3)

    #7. Mostrar estadísticas finales
    print("\n=== ESTADÍSTICAS FINALES ===")
    stats = estadisticas.reporte()
    print(f"Llamadas atendidas: {stats['atendidas']}")
    print(f"Duración total: {stats['duracion_total']:.2f} segundos")
    print(f"Duración promedio: {stats['duracion_promedio']:.2f} segundos")
    print(f"Duración máxima: {stats['max_duracion']:.2f} segundos")

    #8. (Opcional) Llamar al multiprocessing para reporte en paralelo
    from reports.generador_reporte import generar_reporte_paralelo
    generar_reporte_paralelo(estadisticas, llamadas)

if __name__ == "__main__":
    main()


