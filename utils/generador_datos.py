'''
En este modulo se define la clase GeneradorLlamadas, que es responsable de generar una lista de objetos Llamada.
Cada llamada tiene un ID de cliente y una duración aleatoria. El método generar_llamadas permite crear una cantidad específica de llamadas, con un tiempo opcional entre llegadas para simular un entorno más realista.
Como tal genera una lista de llamadas simulando llegada de clientes.
'''

import random
import time
from models.llamada import Llamada

class GeneradorLlamadas:
    @staticmethod
    def generar_llamadas(cantidad, tiempo_entre_llegadas=(0.2, 1.5)):
        """
        Genera una lista de objetos Llamada, simulando tiempo de espera entre llegadas (útil para productor). 
        Si no quieres hilo productor, simplemente llena la cola de una vez.
        """
        llamadas = []
        for i in range(cantidad):
            llamada = Llamada(id_cliente=i)
            llamada.creacion = time.time()   # guardamos timestamp
            llamadas.append(llamada)
            # Simula el tiempo entre llegadas (opcional para productor)
            # time.sleep(random.uniform(*tiempo_entre_llegadas))
        return llamadas
    
