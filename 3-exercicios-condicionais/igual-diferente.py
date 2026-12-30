#### 2. Igual ou diferente

# - **Entrada:** crie duas variáveis numéricas com o mesmo valor.
# - **Processamento:** compare-as com `==` e `!=`, guardando os resultados em variáveis.
# - **Saída:** mostre os dois resultados. Com valores iguais, devem ser `True` e `False`. Depois, mude um valor e observe a saída.
# #

num1 = 10
num2 = 10

diferente = num1 != num2
print(f"Os números {num1} e {num2} são diferentes? {diferente}")

igual = num1 == num2
print(f"Os números {num1} e {num2} são iguais? {igual}")

if (num1 == num2):
    print(igual)
else:
    print(diferente)