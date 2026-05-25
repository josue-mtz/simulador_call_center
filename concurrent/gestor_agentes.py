'''
En este módulo se define la clase GestorAgentes, que se encarga de gestionar el pool de agentes utilizando ThreadPoolExecutor.
El gestor inicia los agentes, les asigna llamadas de la cola y se asegura de que terminen correctamente al finalizar la simulación.
Utiliza un evento para señalizar a los agentes cuándo deben detenerse y espera a que terminen antes de cerrar el pool.
Entonces usa ThreadPoolExecutor para gestionar un número fijo de agentes.
'''

from concurrent.futures import ThreadPoolExecutor, as_completed
import threading

class GestorAgentes:
    def __init__(self, num_agentes, cola_llamadas, estadisticas, evento_fin):
        self.num_agentes = num_agentes
        self.cola = cola_llamadas
        self.estadisticas = estadisticas
        self.evento_fin = evento_fin
        self.executor = None
        self.futures = []

    def iniciar(self):
        """Crea el pool y lanza los agentes."""
        self.executor = ThreadPoolExecutor(max_workers=self.num_agentes)
        from models.agente import Agente   # Import aquí para evitar circular
        for i in range(self.num_agentes):
            agente = Agente(i, self.cola, self.estadisticas, self.evento_fin)
            future = self.executor.submit(agente.trabajar)
            self.futures.append(future)
        print(f"[Gestor] {self.num_agentes} agentes lanzados con ThreadPoolExecutor")

    def detener(self, timeout=5):
        """Señala el fin y espera a que terminen los agentes."""
        self.evento_fin.set()
        for future in as_completed(self.futures, timeout=timeout):
            try:
                future.result()
            except Exception as e:
                print(f"Error al detener agente: {e}")
        self.executor.shutdown(wait=False)
        print("[Gestor] Todos los agentes han terminado")

