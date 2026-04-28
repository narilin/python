def formatear_texto(texto, mayusculas=False, prefijo="", sufijo="", separador=" "):
    # Aplicar mayúsculas si se solicita
    if mayusculas:
        texto = texto.upper()

    # Dividir el texto en palabras
    palabras = texto.split()

    # Aplicar prefijo y sufijo a cada palabra
    palabras_formateadas = [f"{prefijo}{palabra}{sufijo}" for palabra in palabras]

    # Unir las palabras con el separador especificado
    resultado = separador.join(palabras_formateadas)

    return resultado

# Ejemplos de uso
texto_original = "python es un lenguaje versátil"

# Uso básico sin modificaciones
print(formatear_texto(texto_original))
# Imprime: python es un lenguaje versátil

# Convertir a mayúsculas
print(formatear_texto(texto_original, mayusculas=True))
# Imprime: PYTHON ES UN LENGUAJE VERSÁTIL

# Añadir prefijo y sufijo
print(formatear_texto(texto_original, prefijo="«", sufijo="»"))
# Imprime: «python» «es» «un» «lenguaje» «versátil»

# Cambiar el separador
print(formatear_texto(texto_original, separador="-"))
# Imprime: python-es-un-lenguaje-versátil

# Combinación de opciones
print(formatear_texto(
    texto_original,
    mayusculas=True,
    prefijo="#",
    sufijo="!",
    separador="..."
))
# Imprime: #PYTHON!...#ES!...#UN!...#LENGUAJE!...#VERSÁTIL!

# Ejercicio: Definición y uso de funciones
def sumar_puntos(nivel_1, nivel_2):
    """Calcula el total de puntos de dos niveles."""
    total = nivel_1 + nivel_2
    return total

# Llamamos a la función
puntos_totales = sumar_puntos(80, 95)
print(f"El puntaje total del aprendiz es: {puntos_totales}")

# Función que decide si un usuario puede entrar
def verificar_acceso(usuario, contraseña):
    if usuario == "admin" and contraseña == "1234":
        return True
    else:
        return False

# Probando la función
user = input("Usuario: ")
pw = input("Contraseña: ")

if verificar_acceso(user, pw):
    print("¡Bienvenido al sistema!")
else:
    print("Credenciales incorrectas.")