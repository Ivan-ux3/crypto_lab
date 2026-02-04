from ciphers.cesar import cifra_de_cesar
from ciphers.tenis_polar import tenis_polar
from ciphers.atbash import atbash
from ciphers.vigenere import vigenere


def aplicar_pipeline(texto: str, metodos: list) -> str:
    resultado = texto

    for metodo in metodos:
        tipo = metodo.get("tipo")

        if tipo == "tenis_polar":
            resultado = tenis_polar(resultado)

        elif tipo == "cesar":
            deslocamento = metodo.get("deslocamento", 0)
            resultado = cifra_de_cesar(resultado, deslocamento)

        elif tipo == "atbash":
            resultado = atbash(resultado)

        elif tipo == "vigenere":
            chave = metodo.get("chave")
            if not chave:
                raise ValueError("Vigenère requer uma chave")
            resultado = vigenere(resultado, chave)

        else:
            raise ValueError(f"Método não suportado: {tipo}")

    return resultado