#detecta las ip con muchos intentos ssh fallidos
#minimo 3 intentos podemos deducir que es un ataque

LIMITE_INTENTOS = 3
intentos_por_ip = {}

try:
    with open("accesos.log", "r") as archivo:
        for linea in archivo:
            linea_limpia = linea.split()
            if linea_limpia == "":
                continue
            partes=linea_limpia.split(",")
            ip=partes[0]
            servidor=partes[1]
            resultado=partes[2]
            
            if servidor == "ssh" and resultado == "fallido":
                intentos_por_ip[ip] = intentos_por_ip.get(ip, 0) + 1 #CONOCER LA IP Y DETECTAR CUANTAS VESES INTENTAN INGRESAR
                    
except FileNotFoundError:
    print("no se encontro el archivo en accesos.log")

print("IPs con intentos fallidos de SSH:")
for ip, intentos in intentos_por_ip.items():
    if intentos >= LIMITE_INTENTOS:
        print(ip, intentos, "sospechosa")
    else:
        print(ip, intentos, "cantidad")
