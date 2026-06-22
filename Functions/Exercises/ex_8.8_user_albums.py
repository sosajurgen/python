def make_album(artist_name, title, num_songs=None):
    """ Creates a dictionary with artist name, album's title, and a optional Num of songs """
    album = {'Artist Name':artist_name, 'Album Title':title}
    if num_songs:
        album ['songs'] = num_songs
    return album

while True:
    print("\nWhat is the Artist name and Album title? ")
    print("(Press 'q' to exit.)")
    a_name=input("Artis Name:")
    if a_name == 'q':
        break
    a_title=input("Album's Title:")
    print("(Press 'q' to exit.)")
    if a_title == 'q':
        break
    songs = input("Number of Songs optional:")
    print("(Press 'q' to exit.)")
    if songs == 'q':
        break

    print(make_album(a_name,a_title,songs))