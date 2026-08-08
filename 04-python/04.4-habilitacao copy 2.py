#Criando as variaveis e solicitando os valores ao usuario
nome = input("Qual e o seu nome: ") 
idade = int(input("Qual e a  sua idade: "))
possui_carteira = int(input(("possui carteira de motorista? \n (1-sim /  2-não")))

#Criando a condição de desvio 
if idade >= 18:
    if possui_carteira == 1:
        print("pode dirigir")
    else:
        print("não pode dirigir")

else:
    print("Menor de idade")

