from pathlib import Path
import zipfile
import rarfile
import os

rarfile.UNRAR_TOOL = "UnRAR.exe"

pasta = Path("Quadrinhos")

quadrinhos = []

imagens = []

imagens_extraidas = []

imagens_validas = []


#percorrer todos os arquivos na pasta
for arquivo in pasta.iterdir():
    #verificar se existe o arquivo e está no formato cbr ou cbz
    if arquivo.is_file() and arquivo.suffix.lower() in [".cbr", ".cbz"]:
        quadrinhos.append(arquivo)
    # Senão, exibe essa mensagem de erro.
    else:
        print(f"Arquivo {arquivo} não é um quadrinho válido ou não encontrado.")

for arquivo in quadrinhos:
    if arquivo.suffix.lower() == ".cbr":
       print("arquivo encontrado")
       with rarfile.RarFile(arquivo) as gibi:
            print("ok")
    elif arquivo.suffix.lower() == ".cbz":
       print("arquivo encontrado")
       with zipfile.ZipFile(arquivo) as gibi:
            print("ok")

for arquivo in quadrinhos:
    if arquivo.suffix.lower() == ".cbr":
       print("arquivo encontrado")
       with rarfile.RarFile(arquivo) as gibi:
            imagens.extend(gibi.namelist())
    elif arquivo.suffix.lower() == ".cbz":
       print("arquivo encontrado")
       with zipfile.ZipFile(arquivo) as gibi:
            imagens.extend(gibi.namelist())

print(imagens)
     
with rarfile.RarFile("Homem-aranha Noir -2008.cbr") as gibi:
    imagens = gibi.namelist()
    for imagem in imagens:
       if imagem.lower().endswith((".jpg", ".png", ".jpeg")):
           imagens_extraidas.append(imagem)