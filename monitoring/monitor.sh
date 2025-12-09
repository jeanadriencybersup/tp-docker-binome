#!/bin/sh
while true; do
    echo "=============================="
    echo "   MONITORING MAISON (v1)     "
    echo "=============================="
    echo "Heure : $(date)"
    
    if [ -f /app/logs/api.log ]; then
        COUNT=$(wc -l < /app/logs/api.log)
        echo "Nombre total de requêtes : $COUNT"
        echo "--- Dernières logs ---"
        tail -n 3 /app/logs/api.log
    else
        echo "Fichier de logs introuvable..."
    fi
    
    echo ""
    sleep 5
done
