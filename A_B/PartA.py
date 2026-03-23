
import random
class Artist:
    def __init__(self, name, DoB, country, list_albums, list_songs):
        self.name = name
        self.DoB = DoB
        self.country = country
        self.list_albums = []
        self.list_songs = []

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Date of Birth: {self.DoB}")
        print(f"Country: {self.country}")
        print("Albums:")
        for album in self.list_albums:
            print(f"- {album.title}")
        print("Songs:")
        for song in self.list_songs:
            print(f"- {song.title}")

    def add_album(self, album):
        self.list_albums.append(album)
    
    def add_song(self, song):
        self.list_songs.append(song)


class Song:
    def __init__(self, title, artist, year):
        self.title = title
        self.artist = artist
        self.year = year
    def display_info(self):
        print(f"Title: {self.title}")
        print(f"Artist: {self.artist}")
        print(f"Year: {self.year}")

class Album:
    def __init__(self, title, artist, year, list_songs):
        self.title = title
        self.artist = artist
        self.year = year
        self.list_songs = []
    def display_info(self):
        print(f"Title: {self.title}")
        print(f"Artist: {self.artist}")
        print(f"Year: {self.year}")
        print("Songs:")
        for song in self.list_songs:
            print(f"- {song.title}")

    def add_song(self, title, year):
        song = Song(title, self.artist, year)
        self.list_songs.append(song)

class Playlist:
    def __init__(self, title, list_songs):
        self.title = title
        self.list_songs = list_songs

    def add_song(self, song):
        self.list_songs.append(song)

    def print_all_songs(self):
        print(f"Playlist: {self.title}")
        for song in self.list_songs:
            print(f"- {song.title}")
    def sort_playlist(self, order="ASC"):
        if order == "ASC":
            self.list_songs.sort(key=lambda song: song.title)
        elif order == "DESC":
            self.list_songs.sort(key=lambda song: song.title, reverse=True)

    def shuffle_playlist(self):
        random.shuffle(self.list_songs)

#Examples

artist = Artist("Taylor Swift", "March 15, 1985", "USA", [], [])
album = Album("1989", "Taylor Swift", 2010, [])
song1 = Song("Blank Space", "Taylor Swift", 2010)
song2 = Song("Shake It Off", "Taylor Swift", 2010)
song3 = Song("Style", "Taylor Swift", 2010)

artist.add_album(album)
artist.add_song(song1)
artist.add_song(song2)

playlist = Playlist("My Favorite Songs", [song1, song2])

for song in album.list_songs:
    playlist.add_song(song)