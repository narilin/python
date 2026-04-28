#bucle for y sentencia range

#bucle for
frutas = ["manzana", "banana", "cereza"]
for fruta in frutas:
    print(fruta)  # La variable fruta toma el valor de cada elemento de la lista frutas en cada iteracion

#sentencia range
for i in range(5):
    print(i)  # la funcion range es una herramienta que genera secuencias numericas, donde va recorrer de 0 al 4, ya que no incluye 5 
              # esta funcion puede recibir hasta tres parametros:

for i in range(3,8):  # Numeros del 3 al 7
    print(i, end= " ")

for i in range(2, 11, 2):
    print(i, end= " ")  # Numeros pares del 2 al 10

for i in range(10, 0, -1):
    print(i, end=" ")  # Cuenta regresiva

# Los bucles for tambien puede recorrer cada caracter de una cadena
mensaje = "Python"
for letra in mensaje:
    print(letra)

# Bucles for anidados
# Crear una matriz de multiplicación 3x3
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} × {j} = {i*j}", end="\t")
    print()  # Salto de línea después de cada fila

# Bucles while
contador = 1
while contador <= 5:
    print(contador)
    contador += 1  # En un bucle while, evalua una condicion, si es true ejecuta el codigo y vuelve a evaluarla,
                   # cuando es false, el bucle termina y el programa sigue


# break, continue
# break
for numero in range(1, 11):
    if numero == 5:
        print("¡Encontrado el 5! Saliendo del bucle...")
        break
    print(f"Número actual: {numero}")

print("Bucle terminado")  # La instruccion break nos permite salir de un bucle cuando se cumple cierta condicion, aca cuando se encuenrtre el 5

# Continue
for numero in range(1, 11):
    if numero % 2 == 0:  # Si el número es par
        continue  # Saltamos a la siguiente iteración

    print(f"Número impar: {numero}") 

# Combinando break y continue
numeros = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
limite = 50
suma = 0

for num in numeros:
    # Ignoramos múltiplos de 3
    if num % 3 == 0:
        print(f"Omitiendo {num} (múltiplo de 3)")
        continue

    # Sumamos el número
    suma += num
    print(f"Añadiendo {num}: suma = {suma}")

    # Si la suma supera el límite, terminamos
    if suma > limite:
        print(f"Límite de {limite} superado")
        break

# Pass y else en bucles
# Bucle que no hace nada para los números pares
for numero in range(1, 10):
    if numero % 2 == 0:
        pass  # No hacemos nada con los números pares
    else:
        print(f"Procesando número impar: {numero}")  # A diferencia de los comentarios, pass es una instruccion real
                                                     # que python ejecuta, aunque no realiza ninguna operacion

# Clasula de else en bucles
# Buscar un número primo en una lista
numeros = [4, 6, 8, 9, 10, 12]

for num in numeros:
    if num % 2 != 0 and num % 3 != 0:
        print(f"¡Encontrado un primo: {num}!")
        break
else:
    print("No se encontró ningún número primo en la lista") # En este ejemplo, el bloque else se ejecuta porque ningun numero de la lista
                                                            # cumple la condicion y por ende no ejecuta el break