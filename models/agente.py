'''
Este módulo define la clase Agente, que representa a un agente de atención al cliente en un sistema de call center.
Cada agente tiene un ID, una referencia a la cola de llamadas, estadísticas compartidas y un evento para señalizar el fin de su turno.
Por eso define al agente (operador). Cada agente vive en un hilo y atiende llamadas de la cola.
'''

import threading
from concurrent.futures import ThreadPoolExecutor
import time

class Agente:
    def __init__(self, id_agente, cola_llamadas, estadisticas, evento_fin):
        self.id = id_agente
        self.cola = cola_llamadas          #Instancia de ColaLlamadas (con queue interna)
        self.estadisticas = estadisticas   #Instancia de Estadisticas (con Lock)
        self.evento_fin = evento_fin       #threading.Event para señal de cierre
        self.activo = True

    def trabajar(self):
        """Ciclo de vida del agente: toma llamadas de la cola hasta evento_fin."""
        while not self.evento_fin.is_set() or not self.cola.esta_vacia():
            try:
                #Espera hasta 1 segundo por una llamada (evita bloqueo infinito)
                llamada = self.cola.obtener(timeout=1)
                if llamada is None:
                    continue
                print(f"[Agente {self.id}] Atendiendo llamada de cliente {llamada.id_cliente}")
                inicio = time.time()
                llamada.atender()
                duracion = time.time() - inicio
                #Actualizar estadísticas compartidas (usa Lock)
                self.estadisticas.registrar_llamada_atendida(duracion)
                print(f"[Agente {self.id}] Terminó llamada de {llamada.id_cliente} en {duracion:.2f}s")
                #Marcar tarea como completada en la cola (para queue.task_done si usas join)
                self.cola.marcar_completada()
            except Exception as e:
                #Si ocurre error (timeout, etc.) continúa
                continue
        print(f"[Agente {self.id}] Se retira (evento_fin activado y cola vacía)")

