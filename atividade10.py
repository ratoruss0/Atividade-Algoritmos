#Atividade10: Algoritmo para calcular o Volume de um Cilindro Regular
#Professor: Felipe
#Aluna: Eduarda Zahara
#Curso: CST em Análise e Desenvolvimento de Sistemas

raio = float(input("Digite o raio: "))
altura = float(input("Digite a altura: "))
pi = 3.14
area_base = pi * (raio ** 2)
volume = area_base * altura

print("Volume do cilindro:", volume)