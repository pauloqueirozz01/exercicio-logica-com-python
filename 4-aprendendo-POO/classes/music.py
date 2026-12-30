class Music:
  def __init__(self, title, artist, genre, onPlan):
    self.title = title
    self.artist = artist
    self.genre = genre
    self.onPlan = onPlan

  def __str__(self):
    status = (
        "Somente no Plano Premium" 
        if self.onPlan 
        else "Disponível gratuitamente"
      )

    return f"""
Música: {self.title},
Artista: {self.artist},
Gênero Musical: {self.genre}
Disponibilidade: {status}
      """

musica1 = Music(
  title="Bohemian Rhapsody",
  artist="Queen", 
  genre="Rock", 
  onPlan=False)

print(musica1)