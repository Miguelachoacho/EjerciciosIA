from simpleai.search import CspProblem,backtrack,min_conflicts
from itertools import combinations
Variables = {"GPS","HA1","HA2","NI","Alertas","Comunicaciones","MM","SH"}
dominos = {
    "GPS":[1,2,3,4,5,6,7,8,9],
    "HA1":[1,2,3,4,5],
    "HA2":[1,2,3,4,5],
    "NI":[6,7,8],
    "Alertas":[3,4,5,7],
    "Comunicaciones":[1,2,3,4,5,6,7,8,9],
    "MM":[3,7],
    "SH":[4,6,8],
}
restricciones = []
variables_Adyectes = {
    1:[4],
    2:[4],
    3:[4],
    4:[1,2,3,5],
    5:[4],
    6:[7],
    7:[6,8],
    8:[7]

}
#Restricciones de comunicación no adj alerta
def comunicacion_NoAdj_Alerta(var,values):
    comunicacion,alerta = values
    if comunicacion not in variables_Adyectes[alerta] or alerta not in variables_Adyectes[comunicacion]:
        return True
    else:
        return False
    
restricciones.append((("Comunicaciones", "Alertas"),comunicacion_NoAdj_Alerta))
#Restriccion de sistema hidraulico al lado de motores
def sistemaH_adj_Motores(var,values):
    SH,Motores = values
    if SH in variables_Adyectes[Motores] and Motores in variables_Adyectes[SH] :
        return True
    return False

restricciones.append((("SH", "MM"),sistemaH_adj_Motores))
#slot distintos
def differente_slot(var,values):
    return values[0] != values[1]

for disp1,dispo2 in combinations(Variables,2):
    restricciones.append(((disp1,dispo2),differente_slot))

problem = CspProblem(Variables,dominos,restricciones)
solucion = backtrack(
    problem,
    variable_heuristic="MOST_CONSTRAINED_VARIABLE",
    value_heuristic="LEAST_CONSTRAINING_VALUE",
)
print("SOLUCION:")
print(solucion)