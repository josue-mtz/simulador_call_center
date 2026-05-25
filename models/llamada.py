'''
Este módulo define la clase Llamada, que representa una llamada entrante en un sistema de atención al cliente. 
Cada llamada tiene un ID de cliente, una duración (en segundos) y métodos para simular la atención y calcular el tiempo de respuesta.
Entonces define la clase Llamada que representa una llamada entrante.
'''

import time
import random

class Llamada:
    def __init__(self, id_cliente, duracion_segundos=None):
        self.id_cliente = id_cliente
        self.duracion = duracion_segundos if duracion_segundos else random.uniform(2, 8)
        self.inicio_atencion = None
        self.fin_atencion = None

    def atender(self):
        """Simula la atención de la llamada (bloquea por la duración)."""
        self.inicio_atencion = time.time()
        time.sleep(self.duracion)   #Simula el tiempo de llamada
        self.fin_atencion = time.time()

    def tiempo_respuesta(self):
        if self.inicio_atencion:
            #Suponiendo que la llamada se crea justo al llegar a la cola
            return self.inicio_atencion - self.creacion   # necesitas guardar creacion
        return None

#Nota: Para medir tiempo de espera, guarda self.creacion = time.time() en __init__.

