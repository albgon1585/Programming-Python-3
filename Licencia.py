#inic
puntos= int
costo=int
vigencia= str
comision_BCR= 4500
question= str

#inputs
puntos= int(input("Por favor digite la cantidad de puntos acumulados :"))

#Calculos condicionales
if (puntos <=4):
    costo= 5000 
    vigencia= "6 años"
    question= str(input("Su licencia puede ser renovada, ¿desea proceder con el pago en el BCR? si o no :"))
    if question == "si":
            print("Requisitos:\nTener documento de identificación al día y en buen estado,\ntener vigente el dictamen médico digital para licencia, pagar todas las multas de tránsito que tenga pendientes.") 
            print("el costo de la renovacion de su licencia es de ¢:{:,.2f}".format(costo+comision_BCR))
            print("con una vigencia de " + str(vigencia))
    else: 
            print("Requisitos:\nTener documento de identificación al día y en buen estado,\ntener vigente el dictamen médico digital para licencia, pagar todas las multas de tránsito que tenga pendientes.") 
            print("el costo de la renovacion de su licencia es de ¢:{:,.2f}".format(costo))
            print("con una vigencia de " + str(vigencia))

if (puntos >=5 and puntos <=8): 
    costo= 10000
    vigencia= "4 años"
    question= str(input("Su licencia puede ser renovada, ¿desea proceder con el pago en el BCR? si o no :"))
    if question == "si":
            print("Requisitos:\nTener documento de identificación al día y en buen estado,\ntener vigente el dictamen médico digital para licencia, pagar todas las multas de tránsito que tenga pendientes.") 
            print("el costo de la renovacion de su licencia es de ¢:{:,.2f}".format(costo+comision_BCR))
            print("con una vigencia de " + str(vigencia))
    else: 
            print("Requisitos:\nTener documento de identificación al día y en buen estado,\ntener vigente el dictamen médico digital para licencia, pagar todas las multas de tránsito que tenga pendientes.") 
            print("el costo de la renovacion de su licencia es de ¢:{:,.2f}".format(costo))
            print("con una vigencia de " + str(vigencia))
   
if (puntos >=9 and puntos <=11):
    costo= 10000
    vigencia= "3 años"
    question= str(input("Su licencia puede ser renovada, ¿desea proceder con el pago en el BCR? si o no :"))
    if question == "si":
            print("Requisitos:\nTener documento de identificación al día y en buen estado,\ntener vigente el dictamen médico digital para licencia, pagar todas las multas de tránsito que tenga pendientes.") 
            print("el costo de la renovacion de su licencia es de ¢:{:,.2f}".format(costo+comision_BCR))
            print("con una vigencia de " + str(vigencia))
    else: 
            print("Requisitos:\nTener documento de identificación al día y en buen estado,\ntener vigente el dictamen médico digital para licencia, pagar todas las multas de tránsito que tenga pendientes.") 
            print("el costo de la renovacion de su licencia es de ¢:{:,.2f}".format(costo))
            print("con una vigencia de " + str(vigencia))
   
if (puntos ==12): 
    print("su licencia esta suspendida y no puede ser renovada, favor dirigirse a oficinas centrales del COSEVI \no marque al 2522 0900 para mas informacion")


