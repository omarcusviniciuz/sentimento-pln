import pandas as pd


def casos_dificeis_model(modelo):

    casos = pd.read_csv("data/casos_dificeis.csv")
    textos = casos["texto"].tolist()
    previsoes = modelo.predict(textos)
    probabilidades = modelo.predict_proba(textos)
    probabilidades_positivo = probabilidades[:, 1]
    resultado = pd.DataFrame({
        "texto":         casos["texto"],
        "tipo":          casos["tipo"],
        "esperado":      casos["sentimento_esperado"],
        "previsto":      previsoes,
        "prob_positivo": probabilidades_positivo.round(3),
    })

    print(resultado.to_string(index=False))
    resultado.to_csv("resultados/casos_dificeis_predicoes.csv", index=False)





    
    