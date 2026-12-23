
# Importa Path para trabalhar com caminhos de pastas e arquivos
from pathlib import Path

# Importa dataclass para criar classes que armazenam dados de maneira organizada
from dataclasses import dataclass

# Importa zipfile para trabalhar com arquivos compactados no formato CBZ
import zipfile

# Importa rarfile para trabalhar com arquivos compactados no formato CBR
import rarfile

# Importa os recursos do sistema operacional (ainda não utilizado nesta versão)
import os


# Informa ao rarfile onde está o programa responsável por abrir arquivos RAR
rarfile.UNRAR_TOOL = "UnRAR.exe"


# Define o caminho da pasta onde estão armazenados os quadrinhos
pasta = Path("Quadrinhos")


# Cria uma lista vazia para armazenar os caminhos dos quadrinhos encontrados
quadrinhos = []


# Cria uma lista vazia para armazenar os objetos das páginas que forem lidas
paginas_lidas = []


# Define as extensões de imagem que serão consideradas páginas válidas
extensões = (".jpg", ".jpeg", ".png")


# Percorre todos os arquivos e pastas existentes dentro da pasta Quadrinhos
for arquivo in pasta.iterdir():

    # Verifica se o caminho representa um arquivo e se sua extensão
    # corresponde a CBR ou CBZ, ignorando diferenças entre letras maiúsculas
    # e minúsculas na extensão
    if arquivo.is_file() and arquivo.suffix.lower() in [".cbr", ".cbz"]:

        # Adiciona o caminho do quadrinho encontrado à lista quadrinhos
        quadrinhos.append(arquivo)

    # Caso não seja um arquivo com uma das extensões aceitas,
    # executa este bloco
    else:

        # Exibe uma mensagem informando que o item não é um quadrinho válido
        print(f"Arquivo {arquivo} não é um quadrinho válido ou não encontrado.")


# Cria uma classe para representar cada página extraída de um quadrinho
@dataclass
class Pagina:

      # Armazena o nome original da imagem dentro do arquivo compactado
      nome: str

      # Armazena os dados binários da imagem, ou seja, seu conteúdo
      dados: bytes

      # Armazena o caminho do arquivo CBR ou CBZ de onde a imagem veio
      origem: Path


# Define uma função responsável por ler as imagens de um quadrinho aberto
# Recebe o arquivo compactado aberto (gibi) e seu caminho original (arquivo)
def ler_imagem(gibi, arquivo):

    # Cria uma lista temporária para armazenar as páginas deste quadrinho
    paginas_intermediarias = []

    # Percorre os nomes de todos os arquivos existentes dentro do quadrinho
    for imagem in gibi.namelist():

        # Verifica se o nome do arquivo termina com uma das extensões
        # de imagem permitidas, sem diferenciar letras maiúsculas e minúsculas
        if imagem.lower().endswith(extensões):

           # Cria um objeto Pagina com três informações:
           # nome: nome da imagem dentro do quadrinho
           # dados: conteúdo binário da imagem, obtido pelo método read()
           # origem: caminho do quadrinho de onde a imagem foi extraída
           pagina = Pagina(nome=imagem, dados=gibi.read(imagem), origem=arquivo)

           # Adiciona o objeto Pagina à lista temporária
           paginas_intermediarias.append(pagina)

    # Devolve a lista de páginas encontradas para quem chamou a função
    return paginas_intermediarias


# Percorre todos os caminhos de quadrinhos armazenados na lista quadrinhos
for arquivo in quadrinhos:

    # Verifica se a extensão do arquivo é CBR
    if arquivo.suffix.lower() == ".cbr":

       # Exibe uma mensagem informando que um arquivo foi encontrado
       print("arquivo encontrado")

       # Abre o arquivo CBR usando rarfile
       # O bloco with garante o fechamento do arquivo após seu uso
       with rarfile.RarFile(arquivo) as gibi:

           # Chama a função ler_imagem para ler as páginas do CBR
           # extend() adiciona individualmente cada página retornada
           # à lista geral paginas_lidas
           paginas_lidas.extend(ler_imagem(gibi, arquivo))

           # Exibe a quantidade total de páginas armazenadas até agora
           print(len(paginas_lidas))

    # Caso não seja CBR, verifica se a extensão do arquivo é CBZ
    elif arquivo.suffix.lower() == ".cbz":

       # Exibe uma mensagem informando que um arquivo foi encontrado
       print("arquivo encontrado")

       # Abre o arquivo CBZ usando zipfile
       # O bloco with garante o fechamento do arquivo após seu uso
       with zipfile.ZipFile(arquivo) as gibi:

              # Chama a mesma função ler_imagem para ler as páginas do CBZ
              # extend() adiciona as páginas encontradas à lista geral
              paginas_lidas.extend(ler_imagem(gibi, arquivo))

              # Exibe a quantidade total de páginas armazenadas até agora
              print(len(paginas_lidas))


# Inicia a verificação para descobrir se alguma página foi lida sem dados
# False significa que, inicialmente, nenhum erro foi identificado
tem_erro = False


# Percorre todos os objetos Pagina armazenados na lista paginas_lidas
for pagina in paginas_lidas:

    # Verifica se o atributo dados possui algum conteúdo
    # Se houver dados, significa que a imagem foi lida e possui conteúdo
    if pagina.dados:

         # Exibe o nome da página e o quadrinho de onde ela foi lida
         print(f"Pagina {pagina.nome} lida com sucesso da {pagina.origem}")

    # Caso dados esteja vazio, executa este bloco
    else:

       # Altera a variável para indicar que pelo menos uma página apresentou erro
       tem_erro = True

       # Exibe uma mensagem informando qual página apresentou problema
       print(f"Nenhuma pagina encontrada na {pagina.nome} e {pagina.origem}")


# Verifica o resultado geral da leitura das páginas
if tem_erro:

   # Se tem_erro for True, informa que houve pelo menos uma página sem dados
   print("Com erro")

# Caso contrário, significa que nenhuma página vazia foi identificada
else:

   # Informa que a verificação não encontrou páginas sem dados
   print("Sem erro")
