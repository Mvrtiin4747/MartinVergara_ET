

juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],}

inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2],}

def stock_plataforma(plataforma):
    total = 0
    for clave,valor in juegos.items():
        if valor[1].upper() == plataforma.upper():
            cantidad = cantidad + inventrio[clave][1]
            print (f"El stock disponible es de : {cantidad}")

def busqueda_precio(p_min, p_max):
    lista = []
    for clave, valor in inventario.items():
        if valor[1] >= p_min and valor[0] <= p_max and valor[1] > 0 : 
            if juegos[valor][1] + "--" + juegos[valor][0] + "--" + clave:
                lista.append(clave)
             
def actualizar_precio(precio):
    for valor in inventario():
        pass


def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
    pass

def eliminar_juego(codigo):
    pass

