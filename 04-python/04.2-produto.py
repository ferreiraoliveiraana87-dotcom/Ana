# Criando as variaveis e solicitando ao usuario 
nome_produto = input("sigite o nome do produto: ")
valor = float(input("digite o valor do produto: ")) 
desconto =  float(input("digite o porcentual de desconto: "))
  
# Criando a porcentagem e o valor do desconto 
valor_desconto = valor * (desconto / 100)
preco_final = valor - valor_desconto

# Apresentando o preco final do produto ao usuario 
print(f"Produto: {nome_produto} - Preço final: {preco_final}")