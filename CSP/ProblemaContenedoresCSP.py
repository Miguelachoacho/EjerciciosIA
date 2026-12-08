from simpleai.search import min_conflicts, backtrack,CspProblem
from itertools import combinations,product

#BarcoA 20000 contenedores
#BarcoB 25000 contenedores
#BarcoC 10000 contenedores
#BarcoD 23000 contenedores
#BarcoE 12000 contenedores

bienes =[ "bienes" + str(b) for b in range(20)]
alimento =["alimento" + str(a) for a in range(15)]
radioactivo =["radioactivo" + str(r) for r in range(1)]
humanitaria = ["humanitaria" + str(h) for h in range(19)]
militar =["militar" + str(m) for m in range(5)]

variables = bienes+ alimento+ radioactivo + humanitaria + militar

#Dominio

dominios={}

for b in bienes:
    dominios[b]= [
        "A","B","C","D","E"
    ]

for a in alimento:
    dominios[a]= [
        "A","B","D"
    ]

for r in radioactivo:
    dominios[r]= [
        "A","B","C","D","E"
    ]

for h in humanitaria:
    dominios[h]= [
        "A","B","D"
    ]

for m in militar:
    dominios[m]= [
        "A","B","C","D"
    ]

restricciones = []

#Barco distinto alimento y radioactivo
def alimento_dist_radio(vars,values):
    contenedorAlimento,contenedorRadioactivo = values #(alimento0 A, radioactivo 0 A)
    return contenedorAlimento != contenedorRadioactivo

for a,r in product(alimento,radioactivo):   
    restricciones.append(((a,r),alimento_dist_radio))

#Barco distinto alimento y radioactivo
def humanitariaBarcoIgual(vars,values):
    contenedorHumanitario,contenedorHumanitario2 = values #(alimento0 A, radioactivo 0 A)
    return contenedorHumanitario == contenedorHumanitario2

for h1,h2 in combinations(humanitaria,2):   
    restricciones.append(((h1,h2),humanitariaBarcoIgual))

def limite_BarcoA(vars,values):
    count = 0
    for val in values:
        if (val == "A"):
            count+= 1
    return count <= 20

def limite_BarcoB(vars,values):
    count = 0
    for val in values:
        if (val == "B"):
            count+= 1
    return count <= 25

def limite_BarcoC(vars,values):
    count = 0
    for val in values:
        if (val == "C"):
            count+= 1
    return count <= 10

def limite_BarcoD(vars,values):
    count = 0
    for val in values:
        if (val == "D"):
            count+= 1
    return count <= 23

def limite_BarcoE(vars,values):
    count = 0
    for val in values:
        if (val == "E"):
            count+= 1
    return count <= 12

restricciones.append((variables,limite_BarcoA))
restricciones.append((variables,limite_BarcoB))
restricciones.append((variables,limite_BarcoC))
restricciones.append((variables,limite_BarcoD))
restricciones.append((variables,limite_BarcoE))

problem = CspProblem(variables,dominios,restricciones)
#solution = backtrack(problem,variable_heuristic='MOST_CONSTRAINED_VARIABLE',value_heuristic='LEAST_CONSTRAINING_VALUE')
solution = min_conflicts(problem, iterations_limit=10000)
print("Solution: ")
print(solution)
    