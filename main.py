estoque = {}

def consultar_estoque(produto):
    if produto in estoque:
      return True
    else:
      return False

repita = True
cadastro = True
consulta = True
menu = ["cadastro", "consulta", "exibir estoque"]

while repita:
  print("\n Menu:")
  for i in menu:
    print(i)
  processo = input("Digite uma das opções ou 'fim' para encerrar: ")
  if processo.lower() == "cadastro":
    while cadastro:
      nome_prod = input("\n Digite o nome do produto ou 'finalizar' para encerrar o cadastro: ")
      if nome_prod.lower() == 'finalizar':
        cadastro = False
      elif consultar_estoque(nome_prod) ==  True:
        print("\n Produto já cadastrado.")
      else:
        preco_prod = float(input("Digite o preço do produto: "))
        estoque_prod = int(input("Digite a quantidade em estoque do produto: "))
        estoque[nome_prod] = [preco_prod, estoque_prod]
        print("\n Produto cadastrado.")
  elif processo.lower() == "consulta":
    while consulta:
      consulta_prod = input("Digite o produto para consulta ou 'fim': ")
      if consulta_prod.lower() == "fim":
        consulta = False
      else:
        if consulta_prod in estoque:
          print (f"\n {consulta_prod} - Preço: R${estoque[consulta_prod][0]} - Qtd: {estoque[consulta_prod][1]}")
        else:
          print("\n Produto não encontrado.")
  elif processo.lower() == "exibir estoque":
    print("\n Estoque:")
    for produto in estoque:
      print(f"{produto} - Preço: {estoque[produto][0]} - Qtd: {estoque[produto][1]}")
  elif processo.lower() == 'fim':
    print("\n Processo encerrado.")
    repita = False
