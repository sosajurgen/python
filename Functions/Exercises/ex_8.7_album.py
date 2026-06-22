def make_album(artist_name, title, num_songs=None):
    """ Creates a dictionary with artist name, album's title, and a optional Num of songs """
    album = {'Artist Name':artist_name, 'Album Title':title}
    if num_songs:
        album ['songs'] = num_songs
    return album


print(make_album('Bruno Mars','It is'))
print(make_album('Taylor Swift','1994'))
print(make_album('Neffex','Life',8))
