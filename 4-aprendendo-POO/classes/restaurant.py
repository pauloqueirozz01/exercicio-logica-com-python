class Restaurant:
  restaurants = []

  def __init__(self, nome, categoria):
    self.nome = nome
    self.categoria = categoria
    self._ativo = False
    Restaurant.restaurants.append(self)

## Usamos o método __str__ para definir como podemos mostrar o objeto com texto puro
## A saída no terminal agora, não vai ser mais só uma class << objeto >>
## Agora, podemos ver os textos das informações da nossa instância

  def __str__(self):
    return f"""
    Restaurante: {self.nome}, 
    Categoria: {self.categoria}, 
    """

restaurant_italian = Restaurant("La Pasta Food", "Culinária Italiana")

def list_restaurants():
  for restaurant in Restaurant.restaurants:
    print(f"Restaurante: {restaurant.nome}, Categoria: {restaurant.categoria}, Aberto: {ativo}")

# Para alterar a forma como o atributo é lido
# utilizamos o @property, um decorador do Python que te dá a capacidade de pegar um atributo 
# e modificar a forma como esse atributo modificado vai ser lido
@property
def ativo(self):
  return "✅" if self.ativo else "❌"

Restaurant.restaurants.append(restaurant_italian)
list_restaurants()