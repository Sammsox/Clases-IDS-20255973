#SECCIÓN 3: Operadores matemáticos y lógicos

#	Crea tres variables: a = 10, b = 3, c = 5. Calcula y muestra: la suma de a y b, el resultado de a dividido entre b, el residuo de dividir a entre c.
#	Crea una variable numero con valor 7 y muestra True si es mayor que 5, False en caso contrario.
#	Crea dos variables x = 10, y = 10. Usa los operadores is e is not para verificar si apuntan al mismo objeto en memoria.
#	Pide un número al usuario y muestra True si es par, False si es impar (usa el operador %).
#	Crea una variable booleana registrado = True. Usa operadores lógicos (and, or, not) para mostrar combinaciones posibles.
#	Pide al usuario dos números y muestra si el primero es mayor o igual que el segundo.
#	Pide al usuario su edad y muestra si tiene edad suficiente para votar (mayor o igual que 18).
#	Crea un ejemplo que combine operadores relacionales y lógicos, como: edad = 22; estudiante = True; print(edad >= 18 and estudiante).

a = 10
b = 3   
c = 5
suma = a + b
division = a / b
residuo = a % c
print(f"La suma de a y b es: {suma}")
print(f"El resultado de a dividido entre b es: {division}")
print(f"El residuo de dividir a entre c es: {residuo}")

numero = 7
True = numero > 5
False = numero <= 5
print(True) 
print(False)

x = 10
y = 10
print(x is y)
print(x is not y)

num = int(input("Ingresa un número:6"))
par =(num % 6 == 0)
impar =(num % 6 != 0)
print(par)
print(impar)

registrado = True
print(registrado and True) 
print(registrado or False)
print(not registrado)

num1 = int(input("Ingresa el primer número:6"))
num2 = int(input("Ingresa el segundo número:4"))
mayor_o_igual = num1 >= num2
print(mayor_o_igual)

edad = int(input("18"))
puede_votar = edad >= 18
print(puede_votar)

edad = 18
estudiante = True
print(edad >= 18 and estudiante)

