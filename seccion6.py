#SECCIÓN 6: Operadores de string y métodos

#	Crea una variable frase = 'La programación es poderosa'. Muestra un mensaje si la palabra 'poderosa' está dentro de la frase. 
#	Usa el operador not in para verificar si 'Java' no aparece en la frase anterior.
#	Crea una variable palabra = 'hola' y muestra esa palabra repetida 5 veces usando *.
#	Crea una variable texto = 'banana' y muestra cuántas veces aparece la letra 'a'.
#	Crea una variable mensaje = 'El Salvador es un gran país' y muestra la posición donde aparece la palabra 'gran' usando .index().

frase = "La programación es poderosa"
if "poderosa" in frase:
    print("La palabra 'poderosa' está en la frase.")
    if "javaa' not in frase:
        print("La palabra 'Java' no está en la frase.")

palabra = "hola"
repetida = palabra * 5
print(repetida)

texto = "banana"
contador_a = texto.count("a")
print(f"La letra 'a' aparece {contador_a} veces.")

mensaje = "El Salvador es un gran país"
posicion_gran = mensaje.index("gran")
print(f"La palabra 'gran' aparece en la posición: {posicion_gran}")