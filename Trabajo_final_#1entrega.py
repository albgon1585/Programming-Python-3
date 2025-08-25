#variables e importaciones de librerias
import math
nombre_de_los_equipos=[]
numero_juegos=[]
numero_oponentes=[]
resultado_por_partido=[]
puntaje_total=[]
puntaje_snitch=0
puntaje_quaffle=0
nombre_del_equipo=''
oponentes=0
puntaje_juegos=0
puntaje_total1=0
puntaje_total2=0
puntaje_total3=0

#inputs o entradas de valores

nombre_del_equipo=str(input('¿Cual es el nombre del equipo?: '))

puntaje_quaffle=int(input('¿Cuantos quaffles anotó en todos los partidos? digite la cantidad: '))

puntaje_snitch=int(input('¿Cuantas veces atrapo la snitch en todos los partidos? digite la cantidad: '))

puntaje_juegos=int(input('¿Digite el numero de juegos jugados?: '))

oponentes=int(input('¿Cual es el numero de oponentes diferentes con los que jugó?: '))

#definicion de rutinas

def almacenar_equipo(nombre_del_equipo):
    nombre_del_equipo=nombre_del_equipo
    nombre_de_los_equipos.append (nombre_del_equipo)

def calcular_quaffle(puntaje_quaffle):
    if puntaje_quaffle >=1:
        puntaje_quaffle= puntaje_quaffle*10
        resultado_por_partido.append (puntaje_quaffle)
    else:
        resultado_por_partido.append (puntaje_quaffle)
    
def calcular_snitch(puntaje_snitch):
    if  puntaje_snitch>=1:
        puntaje_snitch=puntaje_snitch*30
        resultado_por_partido.append (puntaje_snitch)  
    else:
        resultado_por_partido.append (puntaje_snitch)
 
def calcular_juegos(puntaje_juegos):
    if puntaje_juegos>=5:
        puntaje_juegos=1
        numero_juegos.append (puntaje_juegos)
    else:
        puntaje_juegos= round(math.sqrt(puntaje_juegos)/2.25,2)
        numero_juegos.append (puntaje_juegos)      
  
def calcular_oponentes(oponentes):
    if oponentes==1 or 2:
        oponentes=oponentes/3
        numero_oponentes.append(oponentes)
    else:
        oponentes= 1
        numero_oponentes.append(oponentes)

def calculo_puntaje_total(puntaje_total):
    puntaje_total1=sum(resultado_por_partido)
    puntaje_total2=sum(numero_juegos) 
    puntaje_total3=sum(numero_oponentes)
    puntaje_total=puntaje_total1+puntaje_total2+puntaje_total3
    print(f'El puntaje total del equipo {nombre_de_los_equipos.__getitem__(0)} es de: {round(puntaje_total,2)}')

#flujo de variables llamando rutinas o procesos
nombre_del_equipo=almacenar_equipo(nombre_del_equipo)    
puntaje_quaffle= calcular_quaffle(puntaje_quaffle)
puntaje_snitch= calcular_snitch(puntaje_snitch)
puntaje_juegos=calcular_juegos(puntaje_juegos)
oponentes=calcular_oponentes(oponentes)
puntaje_total=calculo_puntaje_total(puntaje_total)



        
   








    




    




  


