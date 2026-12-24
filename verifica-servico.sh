#!/bin/bash
servico="cron"
estado=$(systemctl is-active $servico)

if [ "$estado" = "active" ]; then 
	echo "$servico está de pé"
else 
	echo "$servico está parado!"
fi
