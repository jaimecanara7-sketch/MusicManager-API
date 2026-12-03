from app.spotify import buscar_en_spotify

try:
    resultados = buscar_en_spotify("Bad Bunny", "artist")

    artistas = resultados["artists"]["items"]

    for artista in artistas:
        print("Nombre:", artista.get("name", "No disponible"))
        print("Spotify ID:", artista.get("id", "No disponible"))
        print("--------------------")

except Exception as error:
    print("Error al buscar en Spotify:")
    print(error)