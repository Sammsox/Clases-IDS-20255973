#SECCIÓN 1: Variables, comentarios y print()

#	Crea tres variables: edad, ciudad y profesion, asígnales valores y muestra un mensaje combinándolos en una sola línea. 
#	Escribe un comentario que explique para qué sirve una variable en un programa.
#	Crea una variable mensaje que contenga el texto 'Bienvenido al curso de Python' y muéstralo.
#	Crea una variable anio_actual con el valor 2025 y una variable anio_nacimiento. Calcula y muestra tu edad restando ambos valores.
#	Declara una variable llamada pi con el valor 3.14159265359. Muestra un mensaje que diga “El valor aproximado de pi es 3.1416”.
#	Explica mediante un comentario qué diferencia hay entre una variable de tipo entero y una de tipo cadena.

edad = 18
lugar = "San Salvador" 
profesion = "Estudiante"
print(f"Tengo {edad} años, vivo en {lugar} y soy {profesion}.")
# Una variable es un espacio en la memoria que almacena un valor que puede cambiar durante la ejecución del programa. 

texto = "Bienvenido al curso de Python"
print(texto)

anio_actual = 2025
anio_nacimiento = 2007
edad = anio_actual - anio_nacimiento
print("Tu edad es:", edad)

pi = 3.14159265359
print(f"El valor aproximado de pi es {pi:.4f}")
# Una variable de tipo entero (int) almacena números sin decimales, mientras que una variable de tipo cadena (str) almacena texto, que puede incluir letras, números y símbolos.

