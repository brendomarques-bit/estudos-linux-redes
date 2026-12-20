ls 

pwd
# Monitor de sinal de clientes

Programa em Python que classifica o sinal de fibra óptica dos clientes e diz quem precisa de visita técnica, com a causa provável do problema.

Sou técnico de telecomunicações e fiz esse projeto para treinar lógica de programação com um problema real do meu dia a dia: olhar o sinal do cliente e decidir o que fazer.

## As faixas de sinal que uso no campo

- **Ótimo:** de -20 a -15 dBm (onde trabalho, o melhor sinal é -15,8 dBm)
- **Razoável:** de -24 a -20 dBm, geralmente refazer conectores
- **Ruim:** de -38 a -24 dBm, cabeamento atenuado ou conector mal encaixado
- **Sem sinal:** abaixo de -38 dBm é fibra rompida, ou sinal 0 (conector desconectado)
- Valor fora dessas faixas cai num aviso de "fora do padrão, verificar equipamento"

## O que o programa faz

1. Percorre a lista de clientes com nome e sinal
2. Classifica cada um numa das faixas acima
3. No final, mostra quantos clientes estão bem e quantos precisam de visita técnica

## O que aprendi fazendo

- Listas paralelas e como pegar nome e sinal na mesma posição com `range(len(...))`
- `if` / `elif` / `else` com duas condições usando `and` e `or`
- Variáveis contadoras para o resumo final
- Que em Python o recuo é quem manda, sem ponto e vírgula

## Como rodar
