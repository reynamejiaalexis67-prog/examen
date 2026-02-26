from entidades.articulos import Articulo
from entidades.cliente import Cliente
from entidades.venta import Venta
from datetime import datetime


articulos1=Articulo("naranja",1.2,40.98)
articulos2=Articulo("leche",1,28.99)
articulo3=Articulo("pan",8,46)
articulo4=Articulo("carne",2,69)

articulos=[articulos1,articulos2,articulos2,articulo4]

Cliente1=Cliente("alejandro",189.97)

venta1=Venta(Cliente,4,datetime,Articulo)

precio_total=venta1.calcular_precio_total()
    
    
print(f"el precio total de la reseta es {precio_total}")

print("")
    