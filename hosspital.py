def validar_rut(rut):
    if rut == "":
        return False
    else:
        return True
def validar_nombrecompleto(nombre_completo):
    if nombre_completo == "":
        return False
    else:
        return True
def validar_edad(edad):
    if edad >= 1:
        return True
    else:
        return False
def validar_nivelurgencia(nivel_urgencia):
    if nivel_urgencia > 1 and nivel_urgencia <= 5:
        return True
    else:
        return False

def registrar_pacientes(pacientes):
    pacientes = []
    rut = input("RUT del paciente: ")
    while not validar_rut(rut):
        print("Error, ingrese un rut correcto.")
        rut = input("RUT del paciente: ")
    nombre_completo = input("Nombre completo: ")
    while not validar_nombrecompleto(nombre_completo):
        print("Error, ingrese un nombre correcto.")
        nombre_completo = input("Nombre completo: ")
    edad = int(input("Edad: "))
    while not validar_edad(edad):
        print("Error, ingrese una edad correcta.")
        edad = int(input("Edad: "))
    nivel_urgencia = int(input("Nivel de urgencia: "))
    while not validar_nivelurgencia(nivel_urgencia):
        print("Error, ingrese un nivel de urgencia válido....")
        nivel_urgencia = int(input("Nivel de urgencia: "))
    paciente = {
        "RUT del paciente": rut,
        "Nombre completo": nombre_completo,
        "Nivel de urgencia": nivel_urgencia
    }
    pacientes.append(paciente)
def buscar_paciente(rut,pacientes):
    for i in range(len(pacientes)):
        if pacientes[i]["RUT del paciente"] == rut:
            print(f"Paciente encontrado con éxito, {rut}")
            return i
        return -1
    else:
        print("No se encontró algun paciente....")
def eliminar_paciente(eliminar_pa,pacientes):
    for i in range(len(pacientes)):
        if eliminar_pa == pacientes[i]["RUT del paciente"]:
            pacientes.pop(i)
            print("Paciente eliminado con éxito....")
            return
        else:   
            print("Paciente no encontrado....")
def actualizar_estado(pacientes,rut):
    posicion = buscar_paciente(rut,pacientes)
    if posicion == -1:
        print("Paciente no encontrado")
        return
    nivel_urgencia = int(input("Nivel de urgencia: "))
    while not validar_nivelurgencia(nivel_urgencia):
        print("Error, intentelo nuevamente.....")
        nivel_urgencia = int(input("Nivel de urgencia: "))
    pacientes[posicion]["Nivel de urgencia"] = nivel_urgencia
    if nivel_urgencia >= 1 and nivel_urgencia <= 2:
        pacientes[posicion]["Estado"] = "BAJA PRIORIDAD"
    elif nivel_urgencia == 3:
        pacientes[posicion]["Estado"] = "PRIORIDAD MEDIA"
    elif nivel_urgencia >= 4 and nivel_urgencia <= 5:
        pacientes[posicion]["Estado"] = "URGENCIA ALTA"
def listar_pacientes(pacientes):
        if len(pacientes) == 0:
            print("Error, no se ha encontrado algun paciente....")
            return
        for paciente in pacientes:
            print(paciente)
def mostrar_menu():
    print("==== SISTEMA HOSPITALARIO ====")
    print("1.- Registrar pacientes")
    print("2.- Consultar pacientes")
    print("3.- Eliminar pacientes")
    print("4.- Actualizar estado")
    print("5.- Listar pacientes")
    print("6.- Salir")
    print("================================")
def leer_op(opcion):
    try:
        opcion = int(input("Escoja del 1 al 6: "))
        while opcion < 1 or opcion > 6:
            print("Error, intentelo nuevamente.")
            opcion = int(input("Escoja del 1 al 6: "))
    except ValueError:
        print("Error, los valores ingresados no son validos....")
pacientes = []
opcion = 0
while opcion != 6:
    mostrar_menu()
    opcion = leer_op(opcion)
    match opcion:
        case 1:
            registrar_pacientes(pacientes)
        case 2:
            rut = input("RUT del paciente a buscar: ")
            posicion = buscar_paciente(rut,pacientes)
            if posicion != -1:
                print(f"Paciente encontrado en la lista: {pacientes}")
            else:
                print("No se ha encontrado algun paciente en la lista....")
        case 3:
            eliminar_paciente(pacientes)
        case 4:
            actualizar_estado(nivel_urgencia,pacientes)
        case 5:
            listar_pacientes(pacientes)
        case 6:
            salir = input("Desea salir?: ").lower()
            if salir == "si":
                print("Saliendo....")
                break
            else:
                print("Seguimos....")
                continue
        case _:
            print("Opcion inválida")