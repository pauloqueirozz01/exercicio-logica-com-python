# Crie uma classe chamada Cliente e pense em 4 atributos. 
# Em seguida, instancie 3 objetos desta classe e atribua valores 
# aos seus atributos através de um método construtor.

# para esse exercício, É OPCIONAL, porquê quero elevar um pouco o nível.
# vou utilizar um módulo nativo do Python datetime para trabalhar com datas e horários.

# Você que está lendo o repositório, 
# vai encontrar um guia para implementar e diferentes formas de utilizar dentro de /6-praticando-libs/datetime
from datetime import datetime

# imprimindo a data e hora do run
print(datetime.now())

class Client:
  def __init__(self, name, email, phone, created_at):
    self.name = name
    self.email = email
    self.phone = phone
    self.created_at = datetime.now()

  def __str__(self):
    created_at_formatted = (
      self.created_at.strftime("%d/%m/%Y %H:%M")
      )
    return f"""
    <== Informações do Cliente ==>
    Nome: {self.name}
    E-mail: {self.email}
    Telefone: {self.phone}
    Criado em: {created_at_formatted}
"""

cliente1 = Client(
    name = "Paulo Queiroz",
    email = "pauloqueirozzdev@gmail.com",
    phone = "85992831740",
    created_at = datetime.now()
  )

cliente2 = Client(
    name = "Maria Silva",
    email = "maria.silva@gmail.com",
    phone = "85999999999",
    created_at = datetime.now()
  )

cliente3 = Client(
    name = "João Souza",
    email = "",
    phone = "85988888888",
    created_at = datetime.now()
  )

print(cliente1)
print(cliente2)
print(cliente3)