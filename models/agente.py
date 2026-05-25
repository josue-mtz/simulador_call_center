'''
Este módulo define la clase Agente, que representa a un agente de atención al cliente en un sistema de call center.
Cada agente tiene un ID, una referencia a la cola de llamadas, estadísticas compartidas y un evento para señalizar el fin de su turno.
Por eso define al agente (operador). Cada agente vive en un hilo y atiende llamadas de la cola.
'''

import time

class Agente:
    def __init__(self, id_agente, cola_llamadas, estadisticas, evento_fin):
        self.id = id_agente
        self.cola = cola_llamadas          # Instancia de ColaLlamadas (con queue interna)
        self.estadisticas = estadisticas   # Instancia de Estadisticas (con Lock)
        self.evento_fin = evento_fin       # threading.Event para señal de cierre
        self.activo = True

    def trabajar(self):
        """Ciclo de vida del agente: toma llamadas de la cola hasta evento_fin."""
        while not self.evento_fin.is_set() or not self.cola.esta_vacia():
            llamada = self.cola.obtener(timeout=1)
            if llamada is None:
                continue

            print(f"[Agente {self.id}] Atendiendo llamada de cliente {llamada.id_cliente}")
            inicio = time.time()
            try:
                llamada.atender()
                duracion = time.time() - inicio
                self.estadisticas.registrar_llamada_atendida(duracion)
                print(f"[Agente {self.id}] Terminó llamada de {llamada.id_cliente} en {duracion:.2f}s")
            except Exception as e:
                print(f"[Agente {self.id}] Error atendiendo llamada {llamada.id_cliente}: {e}")
            finally:
                self.cola.marcar_completada()

        print(f"[Agente {self.id}] Se retira (evento_fin activado y cola vacía)")

