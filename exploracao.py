import pandas as pd


def explorar_dados(df):

    print(df.head())
    print(len(df))
    print(df["sentimento"].value_counts())
    print(df["sentimento"].value_counts(normalize=True) * 100)

    df["n_palavras"] = df["texto"].str.split().str.len()
    media_palavras = df.groupby("sentimento")["n_palavras"].mean()
    print(media_palavras)

    positivo = df[df["sentimento"] == "positivo"]
    print(positivo["texto"].head(3))

    negativo = df[df["sentimento"] == "negativo"]
    print(negativo["texto"].head(3))



    with open("resultados/exploracao.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write("Número de avaliações: " + str(len(df)) + "\n")
        arquivo.write("Distribuição de sentimentos:\n")
        arquivo.write((df["sentimento"].value_counts().to_string()) + "\n")
        arquivo.write("Média de Palavras:" + "\n")
        arquivo.write(media_palavras.to_string() + "\n")
        arquivo.write("exemplo de avaliações positivas:\n")
        for frase in positivo["texto"].head(3):
            arquivo.write("- " + frase + "\n")
        arquivo.write("exemplo de avaliações negativas:\n")
        for frase in negativo["texto"].head(3):
            arquivo.write("- " + frase + "\n")


    