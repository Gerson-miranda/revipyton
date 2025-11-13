def adicionar_intens():
    codigo = input("codigo:")
    descricao = input("Descrição:")
    fabricante = input("Fabricante:")
    preco = float(input("Preço:"))
    quantidade =int(input("Quantidade"))
    with open("estoque.txt","w") as arquivo:
      arquivo.write(f"{codigo},{descricao},{fabricante},{preco},{quantidade}\n")
    print("Item adicionado!!!")

def listar():
   with open ("estoque.txt","r") as arquivo:
      for linha in arquivo:
         item = linha.strip().split(",")
         print(f"Codigo: {item[0]} | Descrição:{item[1]}| Fabricante:{item[2]}| Preço:{item[3]}| Quantidade:{item[4]}")

def alterar():
   codigo = input("Digite o código do item a ser alterado:")
   with open("estoque.txt","w") as arquivo:
      for linha in linhas:
         item = linha.strip().split(",")
         if item[0] == codigo:
            print("Item encontrado.Insira os novo dados:")
            nova_Descricao = input ("Nova Descrição")
            nova_Descricao = input ("Nova Fa")

def menu():
   while True:
      print("\n -- MENU ESTOQUE")
      print("1 - Adicionar Item")
      print("2 - Listar Item")
      print("3 - Alterar Item")
      print("4 - Remover Item")
      print("5 - Sair")
      opcao= input("Escolha um item:")
      if opcao =="1":
         adicionar_intens()
      elif opcao =="2":
         listar()
      elif opcao =="3":
         listar()
      elif opcao =="4":
         listar()
      elif opcao =="5":
         break
      else:
         print("Opção inválida.")
        
menu()