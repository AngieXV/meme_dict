meme_dict = {
            "LOL": "Una respuesta común a algo gracioso",
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "ROFL":"una respuesta a una broma",
            "SHEESH":"ligera desaprobación",
            "CREEPY":"aterrador, siniestro"
            "AGGRO":"ponerse agresivo/enojado"
            }
word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")
print(word)
if word in meme_dict.keys():
    # ¿Qué debemos hacer si se encuentra la palabra?
    print(meme_dict[word])
else:
    # ¿Qué hacer si no se encuentra la palabra?
    print("En estos momentos no se encuentra la palabra que usted busca, intetalo mas tarde por favor")
