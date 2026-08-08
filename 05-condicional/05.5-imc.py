#criando as variaveis e solicitando os dados dop paciente
nome = input("digite o nome do paciente")
altura = float(input("digte a altura do paciente"))
peso = float(input("digite o peso do paciente"))

#calculando o IMC do paciente
imc = peso / (altura ** 2)

#apresentando saude do paciente 
if imc >= 30.0: 
    print("cuidado com a saude")
else:
    print("tudo ok")

#apresentando a situação do paciente
if imc < 18.5:
    print("abaixo do peso")
elif imc < 24.9:
    print("peso normal")
elif imc < 29.9:
    print("sobrepeso")
elif imc < 34.9:
    print("obesidade grau I")
elif imc < 39.9:
    print("obesidade grau II")
else:
    print("obesidade grau III")
          