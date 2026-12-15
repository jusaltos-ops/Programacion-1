# Ejercicio 1: Convertir un texto en numero sin que el programa se caiga o finalice

# texto_ingresado=input("Escribe tu numero favorito:")

# try:
#     numero_favorito= int(texto_ingresado)
#     print("Tu numero Favorito multiplicado por 2 es :" ,numero_favorito*2)
# except ValueError:
#     print("Esto no es un numero entero. Ejemplo Valido 7")


#Ejercicio 2: Repartir cuenta entre amigos
# try:
#     total_cuenta=float(input("Total de cuenta en dolares:"))
#     numero_amigos=int(input("Entre cuantas personas se divide la cuenta?"))
#     pago_por_persona=total_cuenta/numero_amigos
#     print("Cada persona paga:",round(pago_por_persona,2), "dolares")
# except ValueError:
#     print("Error escribe solo numeros(usa punto para decimales)")
# except ZeroDivisionError:
#     print("Error: no se puede dividir la cuenta entre 0 personas")

#Registro de notas
# try:
#     nota_estudiante= float(input("Ingresa la nota del estudiante(0 a 10):"))
# except ValueError as detalle_error:
#     print("La nota debe ser un numero")
#     print("Detalle tecnico:", detalle_error)
# else:
#     if nota_estudiante <0 or nota_estudiante >10:
#         print("La nota debe estar entre 0 y 10")
#     elif nota_estudiante >=7:
#         print("Nota registrada:" ,nota_estudiante, "- APROBADO")
#     else:
#         print("Nota registrada:",nota_estudiante, "-REPROBADO")
# finally:
#     print("Fin del registro de notas")


#Pedir la edad hasta que sea válida
while True:
    try:
        edad_usuario= int(input("Cuantos años tienes?")
        if edad_usuario <0 or edad_usuario >120:
            print("Esas edad no es real. Escribe un valor entre 0 y 120")
        else:
            break #dato es correcto salgo del ciclo
    except ValueError:
        print("Escribe solo numeros enteros. Intenta otra vez")
    print("Gracias, registraste", edad_usuario , "años")




