'''este programa pide números del teclado y los muestra en pantalla mi
mietras que el usuario no presione el número cero'''


calificacion = 1
contador = 0 
suma =0
while calificacion > 0:
    calificacion = int(input("Ingresa la calificacion: "))
    if calificacion > 0:
        suma = suma + calificacion
        print("suma:", suma)
        contador = contador + 1
if contador-1 > 0:
    promedio = suma /(contador-1)
   
    
    
print("Terminaste el ciclo.")