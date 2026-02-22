# This code defines an Album class with a class variable to count the number of album instances created. The class has an initializer that sets the title, artist, and year of the album, and increments the album count each time a new instance is created. There is also a class method to retrieve the total number of albums created. Finally, the code demonstrates creating two album instances and printing the total count before and after their creation.
class Album:
    album_count = 0

    def __init__(self, title, artist, year):
        self.title = title
        self.artist = artist
        self.year = year
        Album.album_count += 1

    @classmethod
    def get_album_count(cls):
        return f" Total number of albums: {cls.album_count}"


print(Album.get_album_count())
album1 = Album("Thriller", "Michael Jackson", 1982)
album2 = Album("Back in Black", "AC/DC", 1980)
print(Album.get_album_count())
