from entidades.cliente import Cliente
from entidades.articulos import Articulo
from datetime import datetime



class Venta:
    
    
    
    def __init__(self,cliente: list[Cliente],objetos_a_comprara:int,fecha:datetime,articulos:list [Articulo]):
        
        self.cliente=cliente
        self.fecha=fecha
        self.articulos=self.articulo
        
        
    def calcular_precio_total(self)->float:
        total= 0
        for i in self.articulos:
            total += i.precio
        return total
        
        
        