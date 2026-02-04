def atbash(texto: str) -> str:
    resultado = ""

    for char in texto:
        if char.isalpha():
            if char.isupper():
                resultado += chr(ord('Z') - (ord(char) - ord('A')))
            else:
                resultado += chr(ord('z') - (ord(char) - ord('a')))
        else:
            resultado += char

    return resultado