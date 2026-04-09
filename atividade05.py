#Atividade05:Algoritmo para converter uma temperatura em graus Celsius, a ser informada pelo usuário, para temperatura em graus Fahrenheit. 
#Professor: Felipe
#Aluna: Eduarda Zahara
#Curso: CST em Análise e Desenvolvimento de Sistemas

celsius = float(input("Digite a temperatura em Celsius: "))
fahrenheit = 32 + (1.8 * celsius)

print("Temperatura em Fahrenheit:", fahrenheit)