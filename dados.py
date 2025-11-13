# with open("dados.txt","w") as arquivo:
#     arquivo.write ("Arthur\n")


#ler os dados
# with open("dados.txt","r")as arquivo:
#     for linha in arquivo:
#         print(linha.strip())

# with open("dados.txt","r")as arquivo:
#     linhas = arquivo.readlines()

# with open("dados.txt","w") as arquivo:
#     for linha in linhas:
#         if linha.strip() =="Henrique":
#             arquivo.write("Darlan\n")
#         else:
#             arquivo.write(linha)

with open("dados.txt","r")as arquivo:
    linhas = arquivo.readlines()

with open("dados.txt","w")as arquivo:
    for linha in linhas:
        if linha.strip()!="Arthur":
            arquivo.write(linha)