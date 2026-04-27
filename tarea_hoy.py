#constantes
DESCUENTO_NINO = 0.50      # menores de 12 años
DESCUENTO_ADULTO_MAYOR = 0.30  # 60 años o más
DESCUENTO_MARTES = 0.20
RECARGO_FIN_SEMANA = 0.15
IVA = 0.19

#Entrada
while True:
    
    nom = input("Ingrese nombre: ")
    while True:
        try:
            edad = int(input("Ingrese edad: "))
            if edad < 0:
                print("La edad debe ser igual o mayor a 0")
            else:
                break
        except ValueError:
            print("Debes ingresar un número válido")
    while True:
        try:
            cant_entradas = int(input("Ingrese cantidad de entradas: "))
            if cant_entradas <= 0:
                print("El número de entradas debe ser mayor a 0")
            else:
                break
        except ValueError:
            print("Debes ingresar un número válido")
    while True:   
        try:        
            precio = float(input("Ingrese precio base de la entrada: "))
            if precio <0:
                print("El precio debe ser mayor a 0")
            else:
                break
        except ValueError:
            print("Debes ingresar un número válido")
       
    dia = input("Ingrese día: ")
    dia = dia.lower()
    dias ="lmvsd"
    bandera = False
    for caracter in dia:
        if caracter in dias:
            bandera = True
            break
    else:
        print("El día ingresado no es válido")

    break

#Descuentos

subtotal = cant_entradas * precio

if edad < 12:
    subtotal = subtotal * DESCUENTO_NINO
elif edad >= 60:
    subtotal = subtotal * (1-DESCUENTO_ADULTO_MAYOR)
else:
    subtotal = subtotal

if dia == "m":
    subtotal = subtotal *(1-DESCUENTO_MARTES)
elif dia == "s" or dia == "d":
    subtotal = subtotal * (1+RECARGO_FIN_SEMANA)
else:
    subtotal = subtotal
#Salida
print(nom.upper())
print(edad)
if edad < 12:
    print("niño")
elif edad < 60 and edad >= 12:
    print("Adulto")
else:
    print("Adulto Mayor")
    
#print(f"El total con descuentos/recargos es: {subtotal}")
cant_iva = precio * IVA
subtotal = subtotal + cant_iva
#print(f"El iva es de: {cant_iva}")
subtotal = round(subtotal, 2)

print(f"El total final es: {subtotal}")

if subtotal <= 10000:
    print("Compra económica")
elif subtotal <= 30000 and subtotal >= 10001:
    print("Compra normal")
else:
    print("Compra alta")
    



                    
              

