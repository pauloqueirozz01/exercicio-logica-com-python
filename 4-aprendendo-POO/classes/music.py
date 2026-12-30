class Music:
  def __init__(self, title, artist, genre, onPlan):
    self.title = title
    self.artist = artist
    self.genre = genre
    self.onPlan = onPlan
    self._is_playing = False  # A música começa como pausada por padrão

  def __str__(self):
    status = (
        "Somente no Plano Premium" 
        if self.onPlan 
        else "Disponível gratuitamente"
      )

    return f"""
    <== Informações do Disco ==>
Música: {self.title},
Artista: {self.artist},
Gênero Musical: {self.genre}
Disponibilidade: {status}
      """

# Utilizando o property e protegendo a classe Music, 
# para que o atributo is_playing não seja acessado diretamente 
# (ou seja, não pode ser alterado de qualquer parte do código.),
# mas sim através do método tocar()
  @property
  def is_playing(self):
    return f" {self.title} Tocando" if self._is_playing else f"{self.title} Pausada"

# Você pode definir o método tocar() antes ou depois do __init__() no corpo da classe.
# O que importa é que ambos estejam no nível correto de indentação:
  def play(self):
    # Dentro do método tocar, vamos alterar o valor do atributo is_playing para True.
    if self.is_playing == "Tocando":
      print(f"{self.title} já está tocando...")
      return

    # Caso não esteja tocando, vai começar a tocar.
    self._is_playing = True
    print(f"Tocando: {self.title}")

  def pause(self):
    # mesma verificação do metodo play, aplicado no pause, verificamos o estado, retornamos caso já esteja no estado que a função busca definir.
    if self.is_playing != "Tocando":
      print(f"{self.title} já está pausada.")
      return

  # Caso não esteja, trocamos o estado do atributo com a execução da função.
    self._is_playing = False
    print(f"{self.title} pausada.")
    
music1 = Music(
  title="Bohemian Rhapsody",
  artist="Queen", 
  genre="Rock", 
  onPlan=False)

music2 = Music(
  title="Shape of You",
  artist="Ed Sheeran",
  genre="Pop",
  onPlan=True)

print(music1)
print(music1.is_playing) # Antes de tocar, is_playing deve ser False
music1.play()
print(music1.is_playing) # Depois de tocar, is_playing deve ser True
music1.pause()
print(music1.is_playing) # Depois de tocar, is_playing deve ser True

print(music2)
print(music2.is_playing) #  Pausando a música antes de começar para testar.
music2.pause()
print(music2.is_playing) # Depois de pausar, is_playing deve ser False e portanto, podemos começar a tocar.
music2.play()
print(music2.is_playing) # Depois de dar play, podemos pausar e mudar o estado da musica.
music2.pause()
print(music2.is_playing) # Depois de pausar, is_playing deve ser False

# Agora para elevar um pouco o nível,
# Imagine que estamos construindo um pequeno Spotify em Python.
# Uma música pode estar tocando ou pausada. Podemos representar essa condição com um atributo chamado is_playing.

# Lá em cima, na inicialização da classe Music, adicionamos o atributo is_playing e definimos seu valor inicial como False, 
# indicando que a música começa pausada por padrão.