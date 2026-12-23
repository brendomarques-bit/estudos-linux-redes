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
journalctl -u cron -n 5 (última 5 linhas do log daquele serviço
