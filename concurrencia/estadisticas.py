'''
Este módulo define la clase Estadisticas, que se encarga de mantener estadísticas compartidas sobre las llamadas atendidas por los agentes. 
Utiliza un Lock para asegurar que las actualizaciones a las estadísticas sean seguras en un entorno concurrente.
En resumen Mantiene contadores globales con protección Lock.
'''

import threading

class Estadisticas:
    def __init__(self):
        self._lock = threading.Lock()
        self.total_llamadas = 0
        self.total_duracion = 0.0
        self.max_duracion = 0.0

    def registrar_llamada_atendida(self, duracion):
        with self._lock:
            self.total_llamadas += 1
            self.total_duracion += duracion
            if duracion > self.max_duracion:
                self.max_duracion = duracion

    def promedio_duracion(self):
        with self._lock:
            if self.total_llamadas == 0:
                return 0
            return self.total_duracion / self.total_llamadas

    def reporte(self):
        with self._lock:
            duracion_promedio = self.total_duracion / self.total_llamadas if self.total_llamadas else 0
            return {
                "atendidas": self.total_llamadas,
                "duracion_total": self.total_duracion,
                "duracion_promedio": duracion_promedio,
                "max_duracion": self.max_duracion
            }
        
