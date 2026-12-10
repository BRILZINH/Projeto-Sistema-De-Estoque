estoque = list()    



ID = 0

def e_valido(valor):
    if valor < 0:
        print('Valor Inválido! Digite um valor válido.')
        return False
    else:
        return True
    

# Pegar codigos de barras de produtos cadastrados e interar no estoque para verificar se o codigo de barras ja existe
def e_valido_barras(codigo_barras, estoque):
    for produto in estoque:
        if produto['barras'] == codigo_barras:
            return True
        
    return False
        

# Pegar os Dados do Produto e Adicionar no Estoque
def coletar_dados():
    global estoque
    while True:
     try:
      nome = input('Digite o nome do produto: ').strip()
      if nome == '':
          print('\nInforme um nome válido para o produto.')
      else:
          break
     except ValueError:
      print('\nValor informado é inválido!')
      
    while True:
        try:
            barras = input('Digite o código de barras do produto: ').strip()
            if not e_valido_barras(barras, estoque):
                break
            else:
                print('\nCódigo de barras já cadastrado!')
                print('\nDigite um código de barras diferente.')
        except ValueError:
            print('\nValor informado é inválido!')

    # Adicionar Preços ao Produtos
    while True:
        try:
            preco = float(input('Digite o preço do produto: '))
            if e_valido(preco):
                break
            else:
                print('\nDigite um valor válido para o preço do produto. ')
        except ValueError:
            print('\nValor informado é Iválido! ')

    # Adicionar Quantidade ao Produto
    while True:
        try:
            quantidade = int(input("Digite a quantidade do produto: "))
            if e_valido(quantidade):
                break
            else:
                print('\nDigite um valor válido para a quantidade do produto. ')
        except ValueError:
            print('\nValor informado é Inválido!')

    return (nome, barras, preco, quantidade)

# Criar o Produto com os Dados coletados
def criar_produto(produto):
    global ID
    ID += 1
    nome, barras, preco, quantidade = produto
    produto = {
        'ID': ID,
        'barras': barras,
        'nome': nome,
        'preco': preco,
        'quantidade': quantidade

    }

    estoque.append(produto)

    return produto

# MENU DO ESTOQUE  
while True:
    print('\n===== ESTOQUE =====')
    print("1 - Cadastrar produto")
    print('2 - Listar produto ')
    print('3 - Buscar produto')
    print("4 - Remover produto")
    print('0 - Sair')

    opcao = input("Escolha: ") 



    # ESTRUTURA PARA CRIAR O PRODUTO
    if opcao == "1":
        produto = coletar_dados()
        produto_criado = criar_produto(produto)

        print("Produto cadastrado com sucesso! ")


    # SE O ESTOQUE TIVER VAZIO SE NAO ACESSAR A LISTA
    elif opcao == "2":
        if len(estoque) == 0:
            print("Estoque vazio")

        for produto in estoque:
            print(produto)


    #  PROCURAR O PRODUTO NA LISTA 
    elif opcao == "3":
        nome_produto = input("digite o nome do produto: ").lower().strip()

        encontrado = False


        for produto in estoque :

            if produto["nome"].lower() == nome_produto :

                print(f'Nome: {produto["nome"]}')
                print(f'Preço: {produto["preco"]}')
                print(f'Quantidade: {produto["quantidade"]}')

                encontrado = True

                break

        if encontrado == False:
           print('\nEsse produto não existe! ')


    # REMOVER O PRODUTO PELO INDICE 
    elif opcao == "4":
        id_produto = int(input("Digite o ID do produto que deseja remover: "))

        encontrado = False

        for produto in estoque :

            if produto["ID"] == id_produto:


                estoque.remove(produto)

                encontrado = True

                print("Produto removido!! ")

                break 
            if encontrado == False:
                print("Produto nao encontrado! ")


    # SAIR DO PROGRAMA
    elif opcao == "0":
        print("Programa encerrado!")
        break

    
    else:
        print("Opcao invalida ")
       

           
                
                

        


    
                


                
            



    
