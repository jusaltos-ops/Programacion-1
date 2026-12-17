#Consulta a un API 
import requests

#llamo o almaceno la URL del endpoint o servicio a consultar



try:
    #Menu de Sistema
    print("******RESTAURANTE********")
    print("1. Plato del Dia: ")
    print("2. Buscar Plato: ")
    opcion= input("Seleccion una opcion:")


    if opcion== "1":
        url= "https://www.themealdb.com/api/json/v1/1/random.php"
    elif opcion=="2":
        nombre=input("Ingrese el nombre del plato:")
        url=f"https://www.themealdb.com/api/json/v1/1/search.php?s={nombre}"
    else:
        print("Opcion incorrecta")
        exit()

    #Hacer el pedido GET al endpoint
    respuesta= requests.get(url,timeout=10) #Tiempo de espera de la respuesta

    #Mostrar el codigo de estado si es 200 significa que todo esta Ok
    print("Codigo de estado:",respuesta.status_code)

    #Si el servidor respondio con error aqui podemos lanzar una excepcion
    respuesta.raise_for_status()

    #Convertir el texto JSON de la respuesta a un diccionario en Python
    datos= respuesta.json()

    if datos["meals"] is None:
        print("No se encontraron platos")
        exit()

    if opcion== "2":
      print("*******PLATOS ENCONTRADOS**********")
        # for comida in datos["meals"]:
        #     print(comida["strMeal"])
      for index, comida in enumerate(datos["meals"], start=1):
            print(index, comida["strMeal"])

    elif opcion== "1":
    #tomar el primer plato consultado
        plato=datos["meals"][0]
    
    #MOstramos los datos principales del plato
        print("*********Plato del Dia***********")
        print("Plato:",plato["strMeal"])
        print("Categoria:",plato["strCategory"])
        print("Pais:",plato["strArea"])
        print("ID:",plato["idMeal"])
        print("Imagen:",plato["strMealThumb"])

        print("********INGREDIENTES*******")

        for index in range(1,20):
            ingrediente=plato[f"strIngredient{index}"]
            if ingrediente:
                print(ingrediente)


except requests.exceptions.Timeout:
    print("La API tarda demasiado en responder")
except requests.exceptions.ConnectionError:
    print("No hay conexion a internet, revisa tu internet")
except requests.exceptions.HTTPError as error:
    print("EL api respondio con error",error)
