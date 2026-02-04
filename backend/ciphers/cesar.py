def cifra_de_cesar(texto: str, deslocamento: int) -> str:
    resultado = ""

    for char in texto:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            novo = chr((ord(char) - base + deslocamento) % 26 + base)
            resultado += novo
        else:
            resultado += char

    return resultado