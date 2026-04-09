#Atividade12: Algoritmo para calcular a Área de um Cilindro Regular.
#Professor: Felipe
#Aluna: Eduarda Zahara
#Curso: CST em Análise e Desenvolvimento de Sistemas

raio = float(input("Digite o raio: "))
altura = float(input("Digite a altura: "))
pi = 3.14
area_base = pi * (raio ** 2)
area_lateral = 2 * pi * raio * altura
area_total = 2 * area_base + area_lateral

print("Área total do cilindro:", area_total)