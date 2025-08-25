#inicializacion de variables y banderas

total_estudiantes=0 
nivel_estudiantes= 0
beca=str
grupo_1=0
grupo_2=0
grupo_3=0
grupo_4=0
grupo_5=0 
estudiantes_becados=0
estudiantes_no_becados=0
tipo_de_beca=0
becas_academicas=0
becas_deportivas=0
equipo_deportivo=0
ajedrez=0
basketball=0
natacion=0
ningun_equipo=0
reporte=str
anual_academica=0
anual_deportiva=0

#LEER ANTES DE USAR EL CODIGO
#captacion de datos bucle o estructura iterativa condicional
#por favor correr el codigo al menos 5 veces para colectar suficiente data y poder imprimir 
# el reporte sino dara error debido a division entre 0 en linea 45, division by zero. 
#Por favor marque 0 para accesar e imprimir el reporte al seleecionar nivel de estudiantes
#el siguiente ciclo corre indefinidamnete hasta que marque 0 para imprimir los resultados
#no exite un numero limite de estudiantes, el usuario decide cuando es suficiente 

nivel_estudiantes=int(input("Inicio de encuesta\n¿En cuál de los siguientes niveles es estudiante?\n 1.Nivel uno\n 2.Nivel dos\n 3.Nivel tres\n 4.Nivel cuatro\n 5.Nivel cinco\n Seleccione una opcion por favor:"))
while nivel_estudiantes ==1 or nivel_estudiantes ==2 or nivel_estudiantes ==3 or nivel_estudiantes ==4 or nivel_estudiantes ==5 or nivel_estudiantes ==0:
    if nivel_estudiantes ==0: 
        total_estudiantes= estudiantes_becados+estudiantes_no_becados
        reporte= str(input("¿Le gustaria imprimir el reporte de las encuestas? si o no:"))
    if reporte =='si':
        print(f'Reporte de encuestas estudiantiles\nEl total de estudiantes que contestaron la encuesta ha sido de:{estudiantes_becados+estudiantes_no_becados}')
        print(f'El total de estudiantes encuestados en cada nivel fue de:\n1.Estudiantes de primer  nivel:{grupo_1}')
        print(f'2.Estudiantes de segundo nivel:{grupo_2}')
        print(f'3.Estudiantes de tercer  nivel:{grupo_3}')
        print(f'4.Estudiantes de cuarto  nivel:{grupo_4}')
        print(f'5.Estudiantes de quinto  nivel:{grupo_5}')
        print('El porcentage total de estudiantes becados es de: {:.1%}'.format(estudiantes_becados/total_estudiantes))
        print('El porcentage total de estudiantes no becados es de: {:.1%}'.format(estudiantes_no_becados/total_estudiantes))
        print('El total mensual en becas academicas es de: ¢{:,.2f}'.format(becas_academicas*50000))
        anual_academica=becas_academicas*50000 #variable para poder sacar el promedio anual en la linea 49
        print('El total anual en becas academicas es de: ¢{:,.2f}'.format(anual_academica*11))
        print('El total mensual en becas deportivas es de: ¢{:,.2f}'.format(becas_deportivas*80000))
        anual_deportiva=becas_deportivas*80000 #variable para sacar el promedio anual en la linea 52
        print('El total anual en becas deportivas es de: ¢{:,.2f}'.format(anual_deportiva*11))
        quit()
    elif reporte=='no':
        quit()
    if nivel_estudiantes ==1:
        grupo_1+=1 #bandera
    elif nivel_estudiantes ==2:
        grupo_2+=1 #bandera
    else:
        grupo_3+=1 #bandera
    if nivel_estudiantes ==4:
        grupo_4+=1 #bandera
    elif nivel_estudiantes ==5:
        grupo_5+=1 #bandera               
    beca=str(input('¿Tiene algun tipo de beca actualmente? si o no:')) #boolean true or false 
    if beca=='si':
        estudiantes_becados+=1 #bandera
        tipo_de_beca= int(input('¿cual de las siguientes becas posee?\n 1.Academica\n 2.Deportiva\n Por favor digite una de las dos opciones:')) 
        if tipo_de_beca==1:
                becas_academicas+=1 #bandera
        else:
            becas_deportivas+=1 #bandera
    elif beca=='no':
        estudiantes_no_becados+=1 #bandera
    equipo_deportivo= int(input('Le gustaria pertenecer alguno de los siguientes equipos deportivos\n 1.Ajedrez\n 2.Basketball\n 3.Natacion\n 4.ninguno\n Por favor escoga una opcion del 1 al 4:'))
    if equipo_deportivo==1:
        ajedrez+=1 #bandera
    elif equipo_deportivo==2:
        basketball+=1 #bandera
    else: 
        natacion+=1 #bandera
    if equipo_deportivo==4:
        ningun_equipo+=1 #bandera          
    nivel_estudiantes=int(input("Inicio de encuesta\n¿En cuál de los siguientes niveles es estudiante?\n 1.Nivel uno\n 2.Nivel dos\n 3.Nivel tres\n 4.Nivel cuatro\n 5.Nivel cinco\n Seleccione una opcion por favor:"))   
        


            





    

    


    