# O Python tem uma módulo nativo chamada Datetime,
# utilizado para trabalhar com datas e horários.
from datetime import datetime

# agora vai ser registrado em uma variavel
now = datetime.now()
print(now)

# imprime 2026-12-29 22:55:56.053185, ( data que foi registrado o now. )

# Ai podemos utilizar o método strftime() permite formatar a data:
now_formatted = now.strftime("%D/%m/%Y %H:%M:%S")
print(now_formatted)