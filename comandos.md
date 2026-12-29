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
