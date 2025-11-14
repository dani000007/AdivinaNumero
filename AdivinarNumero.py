#Libreria para generar numeros random
import random

#Rango de numeros y cantidad de intentos
rango_inferior = 1
rango_superior = 100
intentos_maximos = 10

#Generar numero aleatorio
numero_aleatorio = random.randint(rango_inferior,rango_superior)

#Contador de intentos
intentos_realizados = 0

#Bienvenida del usario y explicacion del juego
print(f"Bienvenido al juego de la adivinanza!")
print(f"Estoy pensando en un numero entre {rango_inferior} y {rango_superior}.")
print(f"Tienes {intentos_maximos} intentos maximos para adivinarlo.")

#Bucle para permitir al usuario adivinar hasta los intentos maximos
while intentos_realizados < intentos_maximos:
    #Solicitamos al usuario que ingrese su intento
    try:
        intento_usuario = int(input(f"Intento {intentos_realizados + 1}/{intentos_maximos}: Ingresa tu intento:"))
    except ValueError:
        print("Por favor, ingresa un numero valido.")
        continue

    #Incrementamos el contador de intentos
    intentos_realizados +=1

    #Comprobamos si el numero ingresado es correcto
    if intento_usuario == numero_aleatorio:
        print(f"¡Felicidades! Adivinaste el número {numero_aleatorio} en {intentos_realizados} intentos.")
        break
    elif intento_usuario < numero_aleatorio:
        print("El numero es mayor. ¡Sigue intentandolo!")
    else:
        print("El numero es menor. ¡Sigue intentandolo!")

#Si no adivina los intentos mostramos el numero correcto
if intento_usuario != numero_aleatorio:
    print(f"Lo siento, no adivinaste el numero. El numero correcto era {numero_aleatorio}.")