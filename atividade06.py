#Atividade06: Algoritmo que dados dois lados de um triângulo retângulo calcule a respectiva hipotenusa. 
#Professor: Felipe
#Aluna: Eduarda Zahara
#Curso: CST em Análise e Desenvolvimento de Sistemas

import math
cateto1 = float(input("Digite o primeiro cateto: "))
cateto2 = float(input("Digite o segundo cateto: "))
hipotenusa = math.sqrt(cateto1*2 + cateto2*2)

print("Hipotenusa:", hipotenusa)