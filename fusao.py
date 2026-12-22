from pathlib import Path
from dataclasses import dataclass
import zipfile
import rarfile
import os

rarfile.UNRAR_TOOL = "UnRAR.exe"

pasta = Path("Quadrinhos")

quadrinhos = []

imagens_validas = []

dados_imagens = []

extensões = (".jpg", ".jpeg", ".png")


#percorrer todos os arquivos na pasta
for arquivo in pasta.iterdir():
    #verificar se existe o arquivo e está no formato cbr ou cbz
    if arquivo.is_file() and arquivo.suffix.lower() in [".cbr", ".cbz"]:
        quadrinhos.append(arquivo)
    # Senão, exibe essa mensagem de erro.
    else:
        print(f"Arquivo {arquivo} não é um quadrinho válido ou não encontrado.")

@dataclass
class Pagina:
      nome: str
      dados: bytes
      origem: str

def ler_imagem(gibi, arquivo):
    for imagem in gibi.namelist():
        if imagem.lower().endswith(extensões):
           imagens_validas.append(imagem)
           dados_imagens.append(gibi.read(imagem))

for arquivo in quadrinhos:
    if arquivo.suffix.lower() == ".cbr":
       print("arquivo encontrado")
       with rarfile.RarFile(arquivo) as gibi:
           ler_imagem(gibi, arquivo)
           print(imagens_validas)
    elif arquivo.suffix.lower() == ".cbz":
       print("arquivo encontrado")
       with zipfile.ZipFile(arquivo) as gibi:
              ler_imagem(gibi, arquivo)
              print(imagens_validas)

     
