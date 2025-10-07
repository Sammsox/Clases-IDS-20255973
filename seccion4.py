#SECCIÓN 4: f-strings y formato de salida

#	Crea tres variables (nombre, producto, precio) y muestra el mensaje: Hola Ana, el producto Laptop cuesta $1200.00 usando una f-string.
#	Pide el nombre y el país de un usuario y muestra: Hola, Carlos de El Salvador, ¡bienvenido!.
#	Crea un mini formulario que pida nombre, edad y ciudad, y luego muestre un resumen de la información en varias líneas usando f-strings.
#	Muestra el área de un rectángulo con base y altura dadas por el usuario. El resultado debe aparecer con dos decimales.
#	Muestra una tabla como esta: Producto: Pan, Precio: $1.50, Cantidad: 4, Total: $6.00 (Usa variables y f-strings).

nombre = "Ana"
producto = "Laptop"
precio = 1200.00
mensaje = f"Hola {nombre}, el producto {producto} cuesta ${precio:.2f}"
print(mensaje)

nombre_usuario = input("Carlos")
pais = input("El salvador ")
print(f"Hola, {nombre_usuario} de {pais}, ¡bienvenido!")

nombre = input("Samuel")
edad = input("18")
ciudad = input("San Salvador")
resumen = f"Nombre: {nombre}\nEdad: {edad}\nCiudad: {ciudad}"
print(resumen)

base = float(input("Ingresa la base del rectángulo:5.55")) 
altura = float(input("Ingresa la altura del rectángulo:3.33"))
area = base * altura
print(f"El área del rectángulo es: {area:.2f}")

producto = "Pan"
precio = 1.50
cantidad = 4
total = precio * cantidad
print(f"producto: {producto}, precio: ${precio:.2f}, cantidad: {cantidad}, total: ${total:.2f}")
