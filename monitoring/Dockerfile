FROM alpine:latest
WORKDIR /app
# On copie le script
COPY monitor.sh .
# On le rend exécutable
RUN chmod +x monitor.sh
# On lance le script au démarrage
CMD ["./monitor.sh"]
