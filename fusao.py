from pathlib import Path
from dataclasses import dataclass
import zipfile
import rarfile
import os

rarfile.UNRAR_TOOL = "UnRAR.exe"

pasta = Path("Quadrinhos")

quadrinhos = []

paginas_lidas = []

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
      origem: Path

def ler_imagem(gibi, arquivo):
    paginas_intermediarias = []
    for imagem in gibi.namelist():
        if imagem.lower().endswith(extensões):
           pagina = Pagina(nome=imagem, dados=gibi.read(imagem), origem=arquivo)
           paginas_intermediarias.append(pagina)
    return paginas_intermediarias

for arquivo in quadrinhos:
    if arquivo.suffix.lower() == ".cbr":
       print("arquivo encontrado")
       with rarfile.RarFile(arquivo) as gibi:
           paginas_lidas.extend(ler_imagem(gibi, arquivo))
           print(len(paginas_lidas))
    elif arquivo.suffix.lower() == ".cbz":
       print("arquivo encontrado")
       with zipfile.ZipFile(arquivo) as gibi:
              paginas_lidas.extend(ler_imagem(gibi, arquivo))
              print(len(paginas_lidas))

#verificação se estão armazenadas tudo corretamente
tem_erro = False
for pagina in paginas_lidas: 
    if pagina.dados:
         print(f"Pagina {pagina.nome} lida com sucesso da {pagina.origem}")
    else:
       tem_erro = True
       print(f"Nenhuma pagina encontrada na {pagina.nome} e {pagina.origem}")

if tem_erro:
   print("Com erro")   
else:
   print("Sem erro")
     
