'''
En este modulo generador_reporte.py se define la función generar_reporte_paralelo, que utiliza multiprocessing.
Pool para procesar registros de llamadas en paralelo, usando multiprocessing.Pool para procesar registros de llamadas en paralelo.
'''

import multiprocessing
import time

def procesar_llamada_para_reporte(llamada):
    """Simula un cálculo pesado (ej. generar resumen de llamada)."""
    #Simula trabajo CPU intensivo
    time.sleep(0.1)
    return {
        "id_cliente": llamada.id_cliente,
        "duracion": llamada.duracion,
        "costo_estimado": llamada.duracion * 0.05  # ejemplo
    }

def generar_reporte_paralelo(estadisticas, lista_llamadas):
    """Usa multiprocessing para generar detalles de cada llamada."""
    print("\n[Multiprocessing] Generando reporte detallado en paralelo...")
    with multiprocessing.Pool(processes=multiprocessing.cpu_count()) as pool:
        resultados = pool.map(procesar_llamada_para_reporte, lista_llamadas)
    print(f"Reporte generado con {len(resultados)} registros.")
    #Guardar en archivo, etc.
    #Por simplicidad, mostramos el primero:
    if resultados:
        print("Ejemplo de registro:", resultados[0])

