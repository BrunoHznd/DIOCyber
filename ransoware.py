from criptography.fernet import fernet
import os

def gerar_chave():
    chave = fernet.generate_key()
    with open("chave.key", "wb") as chave_arquivo:
        chave_arquivo.write(chave)

def carregar_chave():
    return open("chave.key", "rb").read()

def criptografar_arquivo(arquivo):
    chave = carregar_chave()
    f = fernet(chave)
    with open(arquivo, "rb") as arquivo_original:
        conteudo = arquivo_original.read()
    conteudo_criptografado = f.encrypt(conteudo)
    with open(arquivo, "wb") as arquivo_criptografado:
        arquivo_criptografado.write(conteudo_criptografado)

def descriptografar_arquivo(arquivo):
    chave = carregar_chave()
    f = fernet(chave)
    with open(arquivo, "rb") as arquivo_criptografado:
        conteudo = arquivo_criptografado.read()
    conteudo_descriptografado = f.decrypt(conteudo)
    with open(arquivo, "wb") as arquivo_descriptografado:
        arquivo_descriptografado.write(conteudo_descriptografado)

def main():
    gerar_chave()
    for arquivo in os.listdir():
        if arquivo.endswith(".txt"):
            criptografar_arquivo(arquivo)

if __name__ == "__main__":
    main()