import unittest
from PartA import Album, Artist, Playlist, Song
class Tests(unittest.TestCase):
    def test_artist_is_instance(self):
        artist = Artist("Taylor Swift", "01/01/1985", "USA", [], [])
        self.assertIsInstance(artist, Artist)
    def test_song_is_instance(self):
        song = Song("Love Story", "Taylor Swift", "2008")
        self.assertIsInstance(song, Song)

    def test_album_is_instance(self):
        album = Album("Fearless", "Taylor Swift", "2008", [])
        self.assertIsInstance(album, Album)

    def test_playlist_is_instance(self):
        playlist = Playlist("My Favorites", [])
        self.assertIsInstance(playlist, Playlist)



    def test_artist_not_instance(self):
        artist = Artist("Taylor Swift", "01/01/1985", "USA", [], [])
        self.assertNotIsInstance(artist, Song)

    def test_song_not_instance(self):
        song = Song("Love Story", "Taylor Swift", "2008")
        self.assertNotIsInstance(song, Album)
    
    def test_album_not_instance(self):
        album = Album("Fearless", "Taylor Swift", "2008", [])
        self.assertNotIsInstance(album, Playlist)
    
    def test_playlist_not_instance(self):
        playlist = Playlist("My Favorites", [])
        self.assertNotIsInstance(playlist, Artist)


    def test_identical_objects(self):
        song = Song("Love Story", "Taylor Swift", "2008")
        song1 = song
        self.assertIs(song, song1)


    def test_different_objects(self):
        song1 = Song("Love Story", "Taylor Swift", "2008")
        song2 = Song("Love Story", "Taylor Swift", "2008")
        self.assertIsNot(song1, song2)

   
   
    def test_album_add_song(self):
        album = Album("Fearless", "Taylor Swift", "2008", [])
        album.add_song("Love Story", "2008")
        self.assertEqual(len(album.list_songs), 1)

    def test_playlist_add_song(self):
        playlist = Playlist("My Favorites", [])
        song = Song("Love Story", "Taylor Swift", "2008")
        playlist.add_song(song)
        self.assertEqual(len(playlist.list_songs), 1)

    def test_artist_add_album(self):
        artist = Artist("Taylor Swift", "01/01/1985", "USA", [], [])
        album = Album("Fearless", "Taylor Swift", "2008", [])
        artist.add_album(album)
        self.assertEqual(len(artist.list_albums), 1)


    def test_sort_playlist_ascending(self):
        playlist = Playlist("My Favorites", [])
        song1 = Song("Love Story", "Taylor Swift", "2008")
        song2 = Song("Blank Space", "Taylor Swift", "2014")
        playlist.add_song(song1)
        playlist.add_song(song2)
        playlist.sort_playlist(order="ASC")
        self.assertEqual(playlist.list_songs[0].title, "Blank Space")

    def test_sort_playlist_descending(self):
        playlist = Playlist("My Favorites", [])
        song1 = Song("Love Story", "Taylor Swift", "2008")
        song2 = Song("Blank Space", "Taylor Swift", "2014")
        playlist.add_song(song1)
        playlist.add_song(song2)
        playlist.sort_playlist(order="DESC")
        self.assertEqual(playlist.list_songs[0].title, "Love Story")

    def test_shuffle_playlist(self):
        playlist = Playlist("My Favorites", [])
        song1 = Song("Love Story", "Taylor Swift", "2008")
        song2 = Song("Blank Space", "Taylor Swift", "2014")
        playlist.add_song(song1)
        playlist.add_song(song2)
        playlist.shuffle_playlist()
        self.assertIn(playlist.list_songs[0].title, ["Love Story", "Blank Space"])

if __name__ == '__main__':
    unittest.main()

    