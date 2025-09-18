import PyPDF2   # Biblioteca usada para trabalhar com PDFs
import os   # Biblioteca responsável por permitir acesso a arquivos no computador

merger = PyPDF2.PdfMerger() # Cria o mesclador de arquivos

lista_arquivos = os.listdir("arquivos") # Lista os arquivos na pasta arquivos
lista_arquivos.sort()   # Ordena os arquivos
#print(lista_arquivos)

# Percorre a lista de arquivos e verifica se o arquivo é PDF.
# Caso seja, ele mescla os arquivos

for arquivo in lista_arquivos:
    if ".pdf" in arquivo:
        merger.append(f"arquivos/{arquivo}")    # O "f" antes é para formatar o texto de forma dinâmica com o valor da variável

merger.write("pdf_mesclado/PDF_Final.pdf")   # Salva o arquivo PDF