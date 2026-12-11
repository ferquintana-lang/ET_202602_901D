albumes= {
    'AL001': ['Tierra y Mar', 'Los Porteños', 'rock', 2018,'SonidoSur', True],
    'AL002': ['Noche Eterna', 'Dark Room', 'metal', 2020, 'NightLabel, False'],
    'AL003': ['Pop Hits 2022', 'Varios', 'pop', 2022, ' GlobalBeats', False],
    'AL004': ['Alma Latina', 'C. Reyes', 'salsa', 2019, 'RitmoVivo', True],
    'AL005':['Jazz en Casa', 'The Blue Trio', 'jazz', 2021, 'BlueNote',False],
    'AL006':['Electronica 5.0', 'DJ Phantom', 'electronica', 2023, 'WaveSound', False]
    }

catalogo={
    'AL001': [9990, 8],
    'AL002': [11990, 0],
    'AL003': [7990, 15],
    'AL004': [9990, 4],
    'AL005': [13990,2],
    'AL006': [8990,7],
}

def leer_opcion():
    opcion= int(input("Ingrese opción: "))
    try:
        if opcion <= 1 or opcion <= 6:
            return opcion
    except ValueError:
        pass
    print("Opcion invalida, eliga las opciones que le muestra")

def validar_sn(validar):
    if validar == "s" or validar == "n":
        return True
    return False
    
def validar_texto(titulo):
    titulo.strip() != ""

def copias_genero(albumes, catalogo, genero):
    total= 0
    if catalogo[albumes][1].lower() == genero.lower():
        total[catalogo][2].lower()
        (catalogo[albumes][0] + "--" + catalogo)
        
def actualizar_precio(catalogo, codigo, nuevo_precio):
    print("dadwa")

def busqueda_precio(albumes, catalogo, minimo, maximo):
    print("dwada")

def buscar_codigo(diccionario, codigo):
    for clave in diccionario:
        return True
    return False

def agregar_album():
    print("dawda")


while True:
    print("Menu principal")
    print("1. Copias por genero")
    print("2. Búsqueda de álbumes por rango de precio")
    print("3. Actualizar precio de álbum")
    print("4. Agregar álbum")
    print("5. Eliminar álbum")
    print("6. Salir")
    opcion= leer_opcion()
    if opcion == 1:
        genero=input("Ingrese género a consultar: ")
        total=copias_genero(albumes, catalogo, genero)
    elif opcion == 2:
        try:
            minimo=int(input("Ingrese precio minimo: "))
            if minimo <= 0:
                print("Debe ser mayor que cero")
        except ValueError:
            print("Debe ingresar valores enteros")
        
        maximo=int(input("Ingrese precio máximo: "))
        try:
            if maximo <=0:
                print("Debe ser mayor que cero")
        except ValueError:
            print("Debe ingresar valores enteros")
    elif opcion == 3:
        codigo=input("Ingrese codigo del álbum: ")
        precio=int(input("Ingrese nuevo precio: "))
    elif opcion == 4:
        print("-Ingrese los siguientes datos-")
        codigo=input("Ingrese codigo del álbum: ")
        try:
            titulo=input("Ingrese titulo del álbum: ")
            while not validar_texto(titulo):
                print("dawa")
        except ValueError:
            print("Error")
        artista=input("Ingrese al artista del álbum: ")
        genero=input("Ingrese el genero del álbum: ")
        año_de_lanzamiento=int(input("Ingrese el año de lanzamiento del álbum: "))
        sello_discografico=input("Ingrese sello discografico: ")
        es_nacional=input("¿Es nacional? (s/n): ")
        precio=int(input("Ingrese precio: "))
        copias=int(input("Ingrese copias: "))
    elif opcion == 5:
        print("dawa")
    else:
        print("Programa finalizado")
        break
