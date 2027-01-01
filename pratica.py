clientes = [
    {"nome": "Melissa", "sinal": -19},
    {"nome": "Emily", "sinal": -25},
    {"nome": "Regina", "sinal": -17},
    {"nome": "Claudio", "sinal": -30},
]

soma = 0
visitas = []


def classifica(sinal):
    if sinal >= -20:
        return "sinal ótimo"

    elif sinal >= -24:
        return "sinal razoavél"

    else:
        return "sinal ruim"

    
for c in clientes:
   resultado = classifica(c["sinal"])
   print(c["nome"], resultado)
   if resultado == "sinal ruim":
       soma = soma + 1
       visitas.append(c["nome"])

print ("cliente que preciasm de visita técnica:", soma)
print("Nomes dos clientes:", visitas)
