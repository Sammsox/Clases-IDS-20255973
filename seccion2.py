#SECCIÓN 2: input() y conversión de tipos (casting)

#	Pide al usuario su nombre usando input() y muéstrale un saludo personalizado.
#	Pide al usuario su edad y muestra un mensaje con el doble de esa edad. 
#	Pide dos números enteros al usuario, súmalos y muestra el resultado.
#	Pide al usuario un número decimal y muestra su mitad.
#	Pide al usuario su año de nacimiento y calcula su edad (usando 2025 como año actual).
#	Pide al usuario el precio de un producto y el número de unidades. Muestra el total a pagar.
#	Pide al usuario un número entero y muestra el cuadrado de ese número.
#	Pide al usuario dos números y muestra su promedio.
#	Pide al usuario su nombre completo y su edad, y muestra un mensaje con formato f-string como: Hola, Juan Pérez. Tienes 20 años.

nombre = input("¿Cuál es tu nombre? ")
print(f"Hola,samuel bienvenido al curso de Python")

edad = int(input("¿Cuál es tu edad? "))
print(f"El doble de tu edad es: {edad * 2}")

num1 = int(input("Ingresa el primer número entero:6"))
num2 = int(input("Ingresa el segundo número entero:4"))
suma = num1 + num2

num3= float(input("Ingresa un número decimal:8.4"))
mitad = num3 / 2

anio_nacimiento = int(input("¿En qué año naciste?2007"))
edad_calculada = 2025 - anio_nacimiento

precio = float(input("Ingresa el precio del producto:50.75"))
unidades = int(input("Ingresa el número de unidades:3"))
total_a_pagar = precio * unidades

num4= int(input("numero 1 : 6"))
num4= int(input("numero 2 : 4"))
promedio = (num4 + num4) / 2

nombre_completo = input("¿Cuál es tu nombre completo y tu edad? ")
mensaje =  f"Hola, {nombre_completo}. Tienes {edad} años."