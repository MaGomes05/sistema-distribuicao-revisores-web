from datetime import datetime

def calcular_revisores(lista_juizes):
    # garante ordenação correta por data
    lista_ordenada = sorted(lista_juizes, key=lambda x: datetime.strptime(x[2], "%Y-%m-%d"))

    revisores = {}

    n = len(lista_ordenada)

    for i in range(n):
        gabinete = lista_ordenada[i][0]
        juiz_revisor = lista_ordenada[(i + 1) % n][1]
        gabinete_revisor = lista_ordenada[(i + 1) % n][0]

        revisores[gabinete] = {
            "gabinete_revisor": gabinete_revisor,
            "juiz_revisor": juiz_revisor
        }

    return revisores