# Minijuego-python
Pequeño juego interactivo de pyhon para una tarea
print("Despiertas y estás atrabado en una oscura cueva")
print("Encuentra la salida rapido!")

opcion = input("Elige izquierda o derecha > ").lower()

if opcion == "izquierda":
    print("Ves un mounstruo que no reconoces pero lograste pasarlo sin que note tu presencia \n")
    opcion= input("Ahora elige entre izquierda o derecha >")
    if opcion == "izquierda":
        print("Encuentras la salida y logras escapar de la cueva")
    elif opcion == "derecha":
        print("Avanzas hasta una parte muy oscura de la cueva, no ves un precipicio y caes \n")
    else:
        print("Dato invalido. Por favor ingrese derecha o izquierda")
        exit()

elif opcion == "derecha":
    print("Bien, avanzas hacia una cueva iluminada y encuentras un tesoro \n")
    tesoro = input("¿Quieres tomar el tesoro? (si/no) > ").lower()
    if tesoro == "si":
        print("EL TESORO ERA UNA TRAMPA, apenas lo tocas se abre y la tapa con dientes afilados y te devora \n")
        print("Fin del juego")
        exit()
    elif tesoro == "no":
        print("Decides igmnorar el tesoro y vuelves a centrarte a salir de la cueva \n")
    else:
        print("Dato invalido, elige si o no")
        exit()

    opcion = input("Ahora elige entre izquierda o derecha > ").lower()
    if opcion == "derecha":
        print("Encuentras la salida y logras escapar de la cueva")
    elif opcion == "izquierda":
        print("Apenas das la vuelta por el camino una estalactita cae sobre ti y mueres \n")
    else:
        print("Dato invalido. Por favor ingrese derecha o izquierda")
        exit()
else:
    print("Dato invalido. Por favor ingrese derecha o izquierda")
    exit()

print("Fin del juego")
