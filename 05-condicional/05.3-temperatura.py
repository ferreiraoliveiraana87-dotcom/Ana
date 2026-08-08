#criando a variavel  e solicitando a temperatura ao usuario
temperatura = float(input("digite a temperatura em celsius: "))

#criando as regras da condição de SE 
if temperatura < 10:
    print("esta muito frio!")
elif temperatura < 20:
    print("está frio.")
elif temperatura < 30:
    print("está agradável")
else:
    print("está quente")