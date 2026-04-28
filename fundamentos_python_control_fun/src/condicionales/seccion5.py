#if
edad = 20
if edad >= 10:
    print("Eres mayor de edad") # La variable edad se compara con el valor 18, si la condicion e sverdadera, se ejecuta el codigo

hora = 10
if hora >= 6 and hora < 12:
    print("Buenos días.")  # En este bloque de codigo estamos utilizando operadores de comparacion "<,>" y una expresion logica "and"
                           # entonces el mensaje solo se mostrara si la variable hora es mayor o igual a 6 Y menor que 12

#if-else
edad = 17
if edad >= 18:
    print("Puedes votar en las elecciones")
else: 
    print("Aun no tienes edad para votar") # La condicon else se ejecuta únicamente cuando la condicion elif es falsa

#if-elif-else
numero = 0

if numero > 0:
    print("El número es positivo.")
elif numero < 0:
    print("El número es negativo.")
else:
    print("El número es cero.") # La condicion elif evita la necesidad de anidar multiples estructuras if-else,
                                # lo que hace que se mas facil leer el codigo

#match-case
fruta = input("Introduzca una fruta: ")

match fruta:
    case "manzana":
        print("La fruta es una manzana.")
    case "naranja":
        print("La fruta es una naranja.")
    case "plátano":
        print("La fruta es un plátano.")
    case _:
        print("Fruta desconocida.")  # La condicion match-case mejor la legibilidad y consicion del codigo, 
                                    # reeduciendo la necesidad de if-elif-else anidadas

#Operadores logicos en condicionales
#Operador and
edad = 25
ingresos = 30000

if edad >= 18 and ingresos >= 20000:
    print("Eres elegible para el crédito.") # La condicion es verdadera solo si edad es mayor o igual a 18 
                                            # Y ingresos es mayor o igual a 20000, si alguna de las condiciones es falsa,
                                            #  el bloque de codigo no ejecuta

#Operador or
dia = "sábado"

if dia == "sábado" or dia == "domingo":
    print("Es fin de semana.")  # El operador or, devuelve true si al menos una de kas condiciones es verdadera

#Operador not
llueve = False

if not llueve:
    print("Podemos salir al parque.") # El mensaje se imprime si no está lloviendo. El operador not convierte la variable en 
                                      # verdadera si su valor es falsa

#Combinacion de operadores logicos
edad = 17
permiso_parental = True

if (edad >= 18) or (edad >= 16 and permiso_parental):
    print("Puedes obtener la licencia de conducir.")
else:
    print("No cumples los requisitos para la licencia.") # En este caso se verifica si la persona es mayor de 18 años 
                                                         # o si tiene al menos 16 años y cuenta con permiso parental

#Uso de condiciones complejas en declaraciones if
usuario = "admin"
contrasena = "1234"

if usuario == "admin":
    if contrasena == "1234":
        print("Acceso concedido.") # Este es un ejemplo sin operadores logicos


if usuario == "admin" and contrasena == "1234":
    print("Acceso concedido.")  # Aquí estamos utilizando and

#Condicionales anidados
edad = 30
estado_civil = 'soltero'

if edad >= 18:
    if estado_civil == 'casado':
        print('Eres un adulto casado.')
    else:
        print('Eres un adulto soltero.')
else:
    print('Eres menor de edad.')  # En este ejemplo, el primer condicional verifica si la persona es mayor
                                  # o igual a 18 años, dentro de ese mismo bloqueif, hay otro if, que comprueba el estado civil
