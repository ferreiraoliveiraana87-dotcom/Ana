#criando as variaveis e solicitando os dados ao usuario
nome_aluno = input("digite o nome do aluno")
nota_1 =  float(input("digite a priemira nota"))
nota_2 = float(input("digite a segunda nota"))
nota_3 = float(input("digite minha terceira nota") )

#calculando a media das notas do aluno
media = nota_1 + nota_2 + nota_3 /3

print(f"a media do aluno(a) {nome_aluno} é {media}")

#criando as condiçoes 
if media >= 7:
    print("situação: aprovado")
elif media > 4:
    print("situação: recuperação")
else:
    print("situação: reprovado")
    