#criando as variaveis de contagem 
contador_par = 0

#laço de repetição for
for numero in range (1,11):
    if numero % 2 == 0: 
        Print(f"o numero {numero} e PAR")
        Contador_par += 1
    else:
        print(f"o numero {numero} e IMPAR")

print("-" * 20)
print(f"total de números pares encontrados {contador-par}")