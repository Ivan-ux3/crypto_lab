def vigenere(texto: str, chave: str) -> str:
    resultado = ""
    chave = chave.lower()
    indice_chave = 0

    for char in texto:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            desloc = ord(chave[indice_chave % len(chave)]) - ord('a')
            resultado += chr((ord(char) - base + desloc) % 26 + base)
            indice_chave += 1
        else:
            resultado += char

    return resultado