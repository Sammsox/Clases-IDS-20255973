#SECCIÓN 5: Subsetting y slices con []

#	Crea una variable palabra = 'Python' y muestra: la primera letra, las tres primeras letras, las dos últimas letras.
#	Crea una variable frase = 'Aprender Python es divertido' y muestra la palabra 'Python' usando slicing.
#	Pide al usuario una palabra y muestra cuántas letras tiene.
#	Pide al usuario una palabra y muestra su primera y última letra.
#	Crea una variable codigo = 'ABC1234XYZ' y muestra solo la parte numérica usando slice.
#	Crea una variable nombre = 'Juan Pérez' y muestra el apellido usando slice (es decir, utilizando []).

palabra = "Python"
primer_letra = palabra[0]
ultimas_dos_letras = palabra[-2:]
tres_primeras_letras = palabra[:3]
print(f"La primera letra es: {primera_letra}")
print(f"Las tres primeras letras son: {tres_primeras_letras}")
print(f"Las dos últimas letras son: {ultimas_dos_letras}")

frase = "Aprender Python es divertido"
palabra_extraida =  slice(9, 15)
print(f"{palabra_extraida}")

palabra_usuario = input("Ingresa una palabra: Hola ")
longitud_palabra = len(palabra_usuario)
print(f"La palabra tiene {longitud_palabra} letras.")

palabra_usuario = input("Ingresa una palabra: Hola ")
primera_letra = palabra_usuario[0]  
ultima_letra = palabra_usuario[-1]
print(f"La primera letra es: {primera_letra}, La última letra es: {ultima_letra}")

codigo = "ABC1234XYZ"
parte_numerica = slice(3, 7)
print(codigo[parte_numerica])

nombre = "Juan Pérez"
apellido = nombre[5:]
print(f"El apellido es: {apellido}")
