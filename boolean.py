#Construindo a Logica do not

var_1 = True
var_2 = False

print('var_1 {} quando negada fica {}'.format(var_1, not var_1))
print('var_2 {} quando negada fica {}'.format(var_2, not var_2))
print()


var_1_t = True

var_1_f = False

var_2_t = True

var_2_f = False

#Construindo a Lógica do AND (e)

print('Lógica do AND')

print('Quando var_1_t é {} E var_2_t {} o resultado é {}'.format(var_1_t, var_2_t, var_1_t and var_2_t))
print('Quando var_1_f é {} E var_2_t {} o resultado é {}'.format(var_1_f, var_2_t, var_1_f and var_2_t))
print('Quando var_1_t é {} E var_2_f {} o resultado é {}'.format(var_1_t, var_2_f, var_1_t and var_2_f))
print('Quando var_1_f é {} E var_2_f {} o resultado é {}'.format(var_1_f, var_2_f, var_1_f and var_2_f))
print()

#Construindo a Lógica do OR (ou)

print('Lógica do OR')

print('Quando var_1_t é {} OU var_2_t {} o resultado é {}'.format(var_1_t, var_2_t, var_1_t or var_2_t))
print('Quando var_1_f é {} OU var_2_t {} o resultado é {}'.format(var_1_f, var_2_t, var_1_f or var_2_t))
print('Quando var_1_t é {} OU var_2_f {} o resultado é {}'.format(var_1_t, var_2_f, var_1_t or var_2_f))
print('Quando var_1_f é {} OU var_2_f {} o resultado é {}'.format(var_1_f, var_2_f, var_1_f or var_2_f))
print()





#maleável/Testes


A = False
B = False
regra = ((not A) and B) or ((not B) and A)
print(A, B, regra)
print()


A = False
B = True
regra = ((not A) and B) or ((not B) and A)
print(A, B, regra)
print()


A = True
B = False
regra = ((not A) and B) or ((not B) and A)
print(A, B, regra)
print()


A = True
B = True
regra = ((not A) and B) or ((not B) and A)
print(A, B, regra)
print()




#Exercício extra de fixação

print()
print("Exercício de Fixação")
A = True 
B = True
C = True
D = True

regra_A_C = not((A and (not C)))


regra_B_D = (B or D)

regra_D_C = ((not D) and C)

regra_2 = ((regra_A_C or regra_B_D) and regra_D_C)
print(A, B, C, D, "- O resultado será:", regra_2)
print()

#Usando for (para) - Estrutura de Repetição
print("Usando Estrutura de Repetição FOR (para) no exercício de fixação")
print()

valores = [True, False]
for A in valores:
    for B in valores:
        for C in valores:
            for D in valores:
                regra_A_C = not((A and (not C)))

                regra_B_D = (B or D)

                regra_D_C = ((not D) and C)
                
                regra_2 = ((regra_A_C or regra_B_D) and regra_D_C)
                print(A,B,C,D, "- O resultado será:", regra_2)


