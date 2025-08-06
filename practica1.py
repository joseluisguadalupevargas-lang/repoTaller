edad = int(input("Ingresa tu edad: "))

if edad <= 4:
    print("la entrada es gratis.")
elif edad >= 4 and edad <=12:
    print("El cliente paga un boleto infantil de 40.")
elif edad >= 13 and edad <=59:
    print("Paga un boleto general de 70.") 
elif edad >= 60:
    print("paga un boleto de con descuento de 35.")   
else:
    print("Edad no válida.")