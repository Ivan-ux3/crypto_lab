def tenis_polar(texto: str) -> str:
    mapa = {
        'T': 'P', 'E': 'O', 'N': 'L', 'I': 'A', 'S': 'R',
        't': 'p', 'e': 'o', 'n': 'l', 'i': 'a', 's': 'r'
    }

    resultado = ""

    for char in texto:
        resultado += mapa.get(char, char)

    return resultado