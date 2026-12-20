clientes = ["Brendo", "Melissa", "Claudio", "Regina", "Emily"] 
sinal = [-16 , -20, -33, -25, 0]

otimos = 0
visitas = 0

for i in range (len(clientes)):
    nome = clientes[i]
    valor = sinal[i]

    if valor >=-20 and valor <= -15:
        otimos = otimos +1
        print(nome + " esta com ", valor, " ótimo")
    elif valor > -24 and valor < -20:
        otimos = otimos+1
        print ( nome + "esta com ", valor, " sinal rasoavel, refazer conectores")
    elif valor > -38 and valor < -24:
        visitas = visitas+1
        print( nome + " esta com ", valor, " sinal ruim, cabeamento atenuado ou conector mal encaixado")
    elif valor <= -38 or valor == 0:
        visitas = visitas+1
        print(nome + " esta com ", valor, "sem sinal, cabemanto rompido ou conector desconectado")
    else:
        visitas = visitas+1
        print( nome + " esta com ", valor, " fora do padrão, verificar equipamento")


print ("Clientes com sinal que não precisa de visita:", otimos)
print ("Clientes que precisam de visita técnica:", visitas)
    

