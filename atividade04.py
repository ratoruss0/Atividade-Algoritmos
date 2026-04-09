#Atividade04:  Algoritmo para converter um valor em horas e minutos, a ser informado pelo usuário, num formato apenas em minutos.  
#Professor: Felipe
#Aluna: Eduarda Zahara
#Curso: CST em Análise e Desenvolvimento de Sistemas

horas = int(input("Digite as horas: "))
minutos = int(input("Digite os minutos: "))
total_minutos = (horas * 60) + minutos

print("Total em minutos:", total_minutos)