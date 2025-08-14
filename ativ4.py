try:
    with open("inesxistente.txt","r") as arquivos:
        print(arquivos.read)
except FileNotFoundError:
    print("arquivos nao encontrado,criando novo...")
    with open("inesxistente.txt", "w") as arquivos:
        arquivos.write("arquivos criado automaticamente.\n")    
