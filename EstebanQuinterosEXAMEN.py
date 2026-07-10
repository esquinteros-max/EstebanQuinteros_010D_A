juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate']
}

inventario = {
    'G001' : [9990, 7],
    'G002' : [19990, 0],
    'G003' : [42990, 3],
    'G004' : [14990, 5],
    'G005' : [17990, 9],
    'G006' : [39990, 2],
}

def validar_codigo_no_existe(codigo):
    """Valida que el código no esté vacío y no exista en los diccionarios"""
    if codigo.strip() == "":
        return False
    return codigo.upper() not in juegos

def validar_titulo(titulo):
    """Valida que el titulo no este vacio ni solo espacios"""
    return titulo.strip()!= ""

def validar_plataforma(plataforma):
    """Valida que la plataforma no este vacia ni solo espacios"""
    return plataforma.strip()!= ""

def validar_genero(genero):
    """Valida el genero que no este vacio ni solo espacios"""
    return genero.strip()!= ""

def validar_clasificacion(clasificacion):
    """Valida la clasificacion del juego"""
    return clasificacion in ['E', 'T', 'M']

def validar_multiplayer(multiplayer):
    """Valida que multiplayer sea 's' o 'n'"""
    return multiplayer.lower() in ['s', 'n']

def validar_editor(editor):
    """Valida que el editor no esté vacío ni solo espacios"""
    return editor.strip()!= ""

def validar_precio(precio):
    """Valida que el precio sea entero mayor que cero"""
    return isinstance(precio, int) and precio > 0

def validar_stock(stock):
    """Valida que el stock sea entero mayor o igual a cero"""
    return isinstance(stock, int) and stock >= 0

def buscar_codigo(codigo):
    """Retorna True si el codigo existe, False si no existe"""
    return codigo.upper()!= ""

def leer_opcion():
    """Solicita y valida la opcion del menu. Retorna entero valido."""
    while True:
        try:
            opcion = int(input("Ingrese opcion: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
              print("Debe seleccionar una opcion valida")
        except ValueError:
            print("Debe selecionar una opcion valida")

def stock_plataforma():
    """Muestra el stock total de una plataforma especifica"""
    total = 0
    plataforma = plataforma.lower()

    for codigo, datos in juegos.items():
        if datos[1]. lower()== plataforma:
            total += inventario[codigo][1]
        
    print(f"El total de stock disponibles es {total}")


def busqueda_precio(p_min, p_max):
    """Muestra juegos dentro del rango de stock mayor a 0"""
    resultados = []

    for codigo, datos_inv in inventario.items():
        precio = datos_inv[0]
        stock = datos_inv[1]
        if p_min <= precio <= p_max and stock > 0:
            titulo = juegos[codigo][0]
            resultados.append(f"{titulo}--{codigo}")
    
    if len(resultados) == 0:
        print('No hay juegos en ese rango de precios.')
    else:
        resultados.sort()
        print(f"Los juegos encontrados son: {resultados}")

def actualizar_precio(codigo, nuevo_precio):
    """Actualiza el precio si el codigo existe. Retorna bool"""
    if buscar_codigo(codigo):
        inventario[codigo.upper()][0] = nuevo_precio
        return True
    return False

def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
    """Agrega un juego a ambos diccionarios. Retorna bool"""
    if codigo.upper() in juegos:
        return False

    juegos[codigo.upper()] = [titulo, plataforma, genero, clasificacion, multiplayer, editor]
    inventario[codigo.upper()] = [precio, stock]
    return True

def eliminar_juego(codigo):
   """Elimina un juego de ambos diccionarios. Retorna bool"""
   if buscar_codigo(codigo):
      codigo = codigo.upper()
      del juegos[codigo]
      del inventario[codigo]
      return True
   return False

def mostrar_menu():
    print("\n-----MENU PRINCIPAL-----")
    print("1. Stock por plataforma")
    print("2. Busqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("==========================")

def main():
    while True:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            plataforma = input("Ingrese plataforma a consultar: ")
            stock_plataforma(plataforma)
        
        elif opcion == 2:
            while True:
                try:
                    p_min = int(input("Ingrese precio minimo: "))
                    p_max = int(input("Ingrese precio maximo: "))
                    if p_min < 0 or p_max < 0:
                        print("debe ingresar valores enteros")
                        continue
                    if p_min > p_max:
                        print("el precio debe ser menor o igual al maximo")
                        continue
                    break
                except ValueError:
                    print("Debe ingresra valores enteros")

            busqueda_precio(p_min, p_max)
        
        elif opcion == 3:
            while True:
                codigo = input("Ingrese codigo del juego: ")
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                    if not validar_precio(nuevo_precio):
                        print("El precio debe ser un entero mayor que cero")
                        continue
                except ValueError:
                    print("El precio debe ser un entero mayor que cero")
                    continue

                if actualizar_precio(codigo, nuevo_precio):
                    print("Precio actualizado")
                else:
                    print("El codigo no existe")

                continuar = input("Quiere actualizar otro precio ? (s/n)?: ").lower()
                if continuar!= 's':
                    break
        
        elif opcion == 4:
            codigo = input("Ingrese codigo del juego: ")

            if not validar_codigo_no_existe(codigo):
                if codigo.strip() == "":
                    print("El codigo no puede estar vacio")
                    continue
            
            titulo = input("ingrese titulo: ")
            if not validar_titulo(titulo):
                print("El titulo no puede estar vacio")
                continue

            plataforma = input("Ingrese plataforma: ")
            if not validar_plataforma(plataforma):
                print("La plataforma no puede estar vacía")
                continue

            genero = input("Ingrese genero: ")
            if not validar_genero(genero):
                print("El genero no puede estar vacio")
                continue

            clasificacion = input("Ingrese clasifiacion: ")
            if not validar_clasificacion(clasificacion):
                print("La clasificacion debe ser E, T o M")
                continue

            multiplayer_str = input(" Es multijugador ? (s/n): ")
            if not validar_multiplayer(multiplayer_str):
                print("Debe ingresar 's' o 'n'")
                continue
            multiplayer = True if multiplayer_str.lowe() == 's' else False

            editor = input("Ingrese editor: ")
            if not validar_editor(editor):
                print("El editor no puede estar vacio")
                continue

            try:
                precio = int(input("Ingrese precio: "))
                if not validar_precio(precio):
                    print("El precio debe ser un entero mayor que cero")
                    continue
            except ValueError:
                print("El precio debe ser un entero mayor que cero")
                continue

            try:
                stock = int(input("Ingrese stock: "))
                if not validar_stock(stock):
                    print("El stock debe ser un entero mayor o igual a cero")
                    continue
            except ValueError:
                print("El stock debe ser un entero mayor o igual a cero")
                continue
            if agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
                print("Juego agregado")


            if agregar_juego(codigo, titulo, plataforma, genero, clasificacion,
                           multiplayer, editor, precio, stock):
                print("Juego agregado")
            else:
                print("El código ya existe")
        elif opcion == 5:
            codigo = input("Ingrese código del juego: ")
            if eliminar_juego(codigo):
                print("Juego eliminado")
            else:
                print("El código no existe")

        elif opcion == 6:
            print("Programa finalizado.")
            break
if __name__ == "__main__":
    main()         

#comentario