# paso 1: Solicitar al usuario que ingrese la edad al cliente,(Leer el dato ingresado y asignarlo a la variable edad.)

# inicio

edad = int(input(" Ingrese su edad: "))

# Paso 2: verificar si la edad ingresada cumple con el requisito para ingresar a la discoteca.

permitido = True

if edad >= 18:
    permitido = True
else :
    permitido = False        

# Paso 3: Mostrar al usuario si su cliente puede ingresar a la discoteca.
if permitido:
    print (" Hola Bienvenido! Puedes ingresar a la discoteca! ")
else :
    print("Hola no puedes ingresar a la discoteca, sos menor de edad!")

