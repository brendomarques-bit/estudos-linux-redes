# Semana 01 - usuarios e grupos
whoami Quem está logado ( usuario)
id seu ui=1000 ( o número do seu usuário no linux)
groups (Os mesmos grupos, só os nomes)
cat /etc/passwd (arquivos onde os usuarios moram)
sudo adduser nome ( cria usuario novo)
# Serviços e logs (23/12)
systemctl --failed ( lista só os serviços que falharam ( 0 = tudo certo))
systemctl status cron (estado de uma serviço: active (running) = rodando; sobe no boot 
sudo systemctl stop cron (para o serviço (vira inactive/dead, mas continua enabled)
sudo systemctl start cvron ( sobe o serviço de novo)
journalctl -u cron -n 5 (última 5 linhas do log daquele serviço)

#Semana 2 -domingo: script generico e SSh
.verifica-servico.sh cron-> $1 recebe o servico passado na linha de comando
ls -la ~/.ssh -> id_ed25519 (privada, nunca compartilhar) e id_ed255.pub (publica)
sudo apt update -> atualiza a lista de pacotes (sem isso, install da 404)
sudo apt install openssh-server -> instala o servidor SSH
sudo systemctl start ssh -> sobe o servico ssh
cat ~/.ssh/id_ed25519.pub >> ~/.sshauthorizad_keys -> autoriza minha chave a entrar 
ssh brendo@localhost -> entra na maquina por SSH com chave, sem senha
exit -> fecha a conexao SSH
#Semana 3 - redes IP
- ip addr: mostra interface e IP/máscara (ex.: 172.20.187.250/20)
- lo = loopback 127.0.0.1, eth0 = placa de rede
- /20 = máscara CIDR, primeiros 20 bits são a rede
- IP route: default, via = gateway, por onde sai o que não é local 
- ping gateway, ping 8.8.8.8, ping nome separa rota de DNS
- ping sem resposta nem sempre é rede caida, pode ser firewall
#semana 3 - sub-redes
-Rede /24: so o ultimo numero muda. ex: 192.168.88.0/24 vai de .0 a .255
- .0 = rede, .1 = gateway, .255 = broadcast, .2 a .254 = hosts
- Mascara 255.255.255.0 = /24 (24 bits travados)
- Numero menor da barra = rede maior. /20 do WSL: 172.20.176.0 a 172.20.191.255
-DHCP do MicroTik entrega de .10 a .254; .2 a .9 livres p/ IP fixo
- ip addr mostra IP/mascara e brd (broadcast) calculando

# Semana 3 - troubleshooting em camadas
1. ip addr / ip route: tenho Ip? qual o gateway?
2. ping -c 3 8.8.8.8: internet por número (sem DNS)
3. ping -c 3 google.com: internet por nome (com DNS)
4. dig google.com: quem traduz nome em IP (porta 53)
- Número funciona e nome falha = problema de DNS, não de fibra
- dig/nslookup vem no pacote bind9-dnsutils 

#Semana 3 - DHCP na pratica (MicroTik)
- Leases: que pegou IP, qual IP e quando expira (lease de 10 min, renova sozinho)
- D na lista = lease dinamico, entregue pelo DHCP
- Networks: o DHCP entrega IP + mascara + gateway + DNS
- Pool default-dhcp: 192.168.88.10 ate .254
- .2 a .9 livres para IP fixo: IP fixo dentro da faixa do DHCP = conflito 
- Aparelho não aparece nos leases = problema antes do DHCP (cabo, porta, wi-fi)
