'''
En este módulo se define la clase ColaLlamadas, que implementa una cola de llamadas utilizando queue.
Queue para manejar la concurrencia entre productores (clientes) y consumidores (agentes).
Asi mismo envuelve queue.Queue para añadir control y evitar errores comunes.
'''

import queue
import threading

class ColaLlamadas:
    def __init__(self):
        self._cola = queue.Queue()
        self._lock = threading.Lock()   #Para operaciones auxiliares si quieres
        self._total_recibidas = 0

    def agregar(self, llamada):
        """Agrega una llamada a la cola (productor)."""
        self._cola.put(llamada)
        with self._lock:
            self._total_recibidas += 1

    def obtener(self, timeout=None):
        """Obtiene una llamada (consumidor). Retorna None si timeout."""
        try:
            return self._cola.get(timeout=timeout)
        except queue.Empty:
            return None

    def marcar_completada(self):
        """Indica que una llamada fue totalmente procesada."""
        self._cola.task_done()

    def esta_vacia(self):
        return self._cola.empty()

    def tamaño(self):
        return self._cola.qsize()

    def esperar_vacio(self):
        """Bloquea hasta que todas las llamadas sean procesadas."""
        self._cola.join()

    def total_recibidas(self):
        with self._lock:
            return self._total_recibidas