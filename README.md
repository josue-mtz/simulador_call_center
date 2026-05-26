# SimuCall Multi-Hub - Simulador de Call Center Concurrente

Proyecto final de programación para simular la operación de un call center con múltiples agentes y cola de llamadas.

## ¿Qué hace?
Simula un sistema en el que `N` agentes atienden llamadas de una cola compartida. Cada llamada tiene una duración aleatoria y se procesa usando un `ThreadPoolExecutor`.
Al terminar el procesamiento de llamadas, se genera un reporte detallado en paralelo usando `multiprocessing.Pool`.

## Estructura del proyecto
- `main.py`: punto de entrada de la aplicación.
- `concurrencia/`: contiene la cola de llamadas, estadísticas y el gestor de agentes.
- `models/`: define los objetos de dominio como `Llamada` y `Agente`.
- `reports/`: genera reportes paralelos de llamadas atendidas.
- `utils/`: genera los datos de entrada para la simulación.

## Cómo funciona
1. `main.py` crea la cola, las estadísticas y un evento de terminación.
2. Se generan llamadas y se agregan a la cola.
3. Se lanza `GestorAgentes` con `ThreadPoolExecutor` para procesar llamadas concurrentemente.
4. Cada agente toma llamadas de la cola, las atiende y actualiza estadísticas protegidas por `Lock`.
5. El hilo principal espera con `queue.join()` hasta que todas las llamadas terminen.
6. Se activa el `Event` para detener a los agentes y se genera un reporte en paralelo.

## Concurrencia implementada
- `queue.Queue` para la cola de llamadas.
- `ThreadPoolExecutor` para ejecutar agentes en hilos.
- `Lock` para proteger estadísticas compartidas.
- `Event` para señalizar el fin de la simulación.
- `multiprocessing.Pool` para generación paralela de reportes.

## Cómo ejecutar
Desde la carpeta del proyecto:

```bash
python main.py
```

## Errores corregidos
- Renombrada la carpeta `concurrent` a `concurrencia` para evitar conflicto con el paquete estándar `concurrent` de Python.
- Corregido deadlock en `Estadisticas.reporte()` al dejar de anidar bloqueos en el mismo `Lock`.
- Asegurada la inicialización de `Llamada.creacion` para poder calcular tiempos de respuesta.
- Mejorado el cierre de agentes en `GestorAgentes.detener()` usando `concurrent.futures.wait()`.
- Reforzado el manejo de cada llamada en `Agente.trabajar()` para siempre llamar a `cola.marcar_completada()`.

## Notas
- No requiere dependencias externas; usa solo librerías estándar de Python.
- Ideal para experimentar con diferentes valores de agentes y número de llamadas.
