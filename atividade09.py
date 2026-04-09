#Atividade09: Algoritmo para calcular o valor da nova prestação com atraso
#Professor: Felipe
#Aluna: Eduarda Zahara
#Curso: CST em Análise e Desenvolvimento de Sistemas

prestacao = float(input("Digite o valor da prestação: "))
taxa = float(input("Digite a taxa de juros (%): "))
dias = int(input("Digite a quantidade de dias de atraso: "))
taxa = taxa / 100

nova_prestacao = prestacao + (prestacao * taxa * dias)
print("Nova prestação:", nova_prestacao)