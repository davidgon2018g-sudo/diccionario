meme_dict = {
    "CRINGE": "Algo muy raro o vergonzoso",
    "LOL": "Algo muy gracioso",
    "PRO": "Alguien muy bueno en algo"
}

word = input("Escribe una palabra que no entiendas (en mayúsculas): ")

if word in meme_dict:
    print(meme_dict[word])
else:
    print("Esa palabra no está en el diccionario")
