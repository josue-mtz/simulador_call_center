'''
Este módulo define la clase Cliente, que representa a un cliente que realiza una llamada al call center. 
Cada cliente tiene un ID único. En este modelo simple, el cliente no tiene comportamiento activo..
Es un cliente sencillo, solo tiene ID. Se podría extender.
'''

class Cliente:
    def __init__(self, id_cliente):
        self.id = id_cliente