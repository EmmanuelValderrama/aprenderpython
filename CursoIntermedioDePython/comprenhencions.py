sample_articles = [
    {
        "title": "Python logra nuevo éxito",
        "source": {"name": "TechNews"},
        "description": "Gran noticia",
        "category": "Tecnología",
    },
    {
        "title": "Mercado en crisis",
        "source": {"name": "Finance"},
        "description": "Análisis completo",
        "category": "Economía",
    },
    {
        "title": "Nueva tecnología",
        "source": {"name": "TechNews"},
        "description": "Innovación",
        "category": "Tecnología",
    },
    {
        "title": "Deportes hoy",
        "source": {"name": "Sports"},
        "description": "Resultados",
        "category": "Deportes",
    },
    {
        "title": "Política actual",
        "source": {"name": "News"},
        "description": "Actualidad",
        "category": "Política",
    },
    {
        "title": "Ciencia avanza",
        "source": {"name": "Science"},
        "description": "Descubrimientos",
        "category": "Ciencia",
    },
]


# def extrac_titles_tradicional(articles):
#     """extre solo los titulos usando un for"""
#     titles = []  # aqui declaramos la variable en la que lo vamos a guardar
#     for article in articles:  # creamos el bucle for
#         if len(articles) > 200:
#             titles.append(article["title"])
#     return titles  # imprime la lista


# def extrac_titles(articles):
#     return [article["title"] for article in articles if len(article["title"]) > 10]


def extracy_article_sumaries(articles):
    return {article["title"]: article["description"] for article in articles}


def extrac_fomts_articles(articles):
    return set([article["source"]["name"] for article in articles])


print(extrac_fomts_articles(sample_articles))
# print(extrac_titles_tradicional(sample_articles))
# print("------------------------------------------")
# print(extrac_titles(sample_articles))
# print(extracy_article_sumaries(sample_articles))



