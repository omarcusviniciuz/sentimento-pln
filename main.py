import pandas as pd
import re
import os
import numpy as np

from sklearn.model_selection import train_test_split, StratifiedKFold, cross_validate
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import make_scorer, f1_score
from sklearn.metrics import confusion_matrix, classification_report
from src.exploracao import explorar_dados
from src.casos_dificeis import casos_dificeis_model

stopwords = [
    "a", "o", "as", "os",
    "um", "uma", "uns", "umas", 
    "de", "do", "da", "dos", "das",
    "em", "no", "na", "nos", "nas",
    "para", "por", "com",
    "e", "ou", "que"
]

def tratar_texto(texto, remover_stopwords=True):
    texto = texto.lower()
    palavras = re.findall(r"[a-záàâãéêíóôõúçü]+", texto)
    if remover_stopwords:
        palavras = [p for p in palavras if p not in stopwords]

    return " ".join(palavras)


df = pd.read_csv("data/Avaliacoes.csv")
os.makedirs("resultados", exist_ok=True)
explorar_dados(df)

docs = df["texto"].fillna("").tolist()
y = df["sentimento"]


X_train, X_test, y_train, y_test = train_test_split(
    docs,
    y,
    test_size=0.25,
    stratify=y,
    random_state=42
)


configuracoes = {
    "A": (CountVectorizer, False),
    "B": (TfidfVectorizer, False),
    "C": (CountVectorizer, True),
    "D": (TfidfVectorizer, True)
}


cv_5 = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

resultados_cv = []

for nome, (tipo_vetorizador, remover) in configuracoes.items():

   
    vetorizador = tipo_vetorizador(
        preprocessor=lambda texto: tratar_texto(
            texto,
            remover_stopwords=remover
        )
    )

   
    modelo = Pipeline([
        ("vetorizador", vetorizador),
        ("classificador", LogisticRegression(max_iter=1000))
    ])

    # Validação cruzada
    metricas = cross_validate(
        modelo,
        X_train,
        y_train,
        cv=cv_5,
        scoring={
            "acc": "accuracy",
            "f1": make_scorer(f1_score, average="weighted")
        },
        return_estimator=True
    )

  
    vocabulario = sum(
        len(est.named_steps["vetorizador"].vocabulary_)
        for est in metricas["estimator"]
    ) / 5

    resultados_cv.append({
        "config": nome,
        "stopwords": "removidas" if remover else "mantidas",
        "vetorizador": tipo_vetorizador.__name__,
        "vocabulario": round(vocabulario, 2),
        "acc_cv_media": metricas["test_acc"].mean(),
        "acc_cv_desvio": metricas["test_acc"].std(),
        "f1_cv_media": metricas["test_f1"].mean(),
        "f1_cv_desvio": metricas["test_f1"].std()
    })



tabela_cv = pd.DataFrame(resultados_cv)

print(tabela_cv.to_string(index=False))


melhor_config = tabela_cv.loc[
    tabela_cv["f1_cv_media"].idxmax()
]

print("\nMelhor configuração:")
print(melhor_config)


tabela_cv.to_csv(
    "resultados/comparacao.csv",
    index=False
)

print("\nArquivo salvo em resultados/comparacao.csv")




config_id = melhor_config["config"]

tipo_vetorizador, remover = configuracoes[config_id]


vetorizador = tipo_vetorizador(
    preprocessor=lambda texto: tratar_texto(
        texto,
        remover_stopwords=remover
    )
)

modelo_final = Pipeline([
    ("vetorizador", vetorizador),
    ("classificador", LogisticRegression(max_iter=1000))
])


modelo_final.fit(X_train, y_train)


previsoes = modelo_final.predict(X_test)
probabilidades = modelo_final.predict_proba(X_test)
 
classes = modelo_final.classes_

matriz = confusion_matrix(
    y_test,
    previsoes,
)

matriz_df = pd.DataFrame(
    matriz,
    index=classes,
    columns=classes
)

matriz_df.to_csv("resultados/matriz_confusao.csv")

print("Matriz de confusão:")
print(matriz_df)



relatorio = classification_report(
    y_test,
    previsoes,
    zero_division=0
)

with open("resultados/relatorio_classificacao.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write(relatorio)

print("\nRelatório de classificação:")
print(relatorio)



erros = []

for i in range(len(previsoes)):

    if previsoes[i] != y_test.iloc[i] if hasattr(y_test, "iloc") else previsoes[i] != y_test[i]:

        erros.append({
            "texto": X_test[i],
            "real": y_test.iloc[i] if hasattr(y_test, "iloc") else y_test[i],
            "previsto": previsoes[i],
            "probabilidade": probabilidades[i].max()
        })

erros_df = pd.DataFrame(erros)
erros_df.to_csv(
    "resultados/erros.csv",
    index=False
)



classificador = modelo_final.named_steps["classificador"]
vetorizador = modelo_final.named_steps["vetorizador"]

palavras = vetorizador.get_feature_names_out()
coeficientes = classificador.coef_[0]


indices_positivos = np.argsort(coeficientes)[-10:][::-1]


indices_negativos = np.argsort(coeficientes)[:10]

palavras_influentes = []

for indice in indices_positivos:
    palavras_influentes.append({
        "palavra": palavras[indice],
        "sentimento": classes[1],
        "coeficiente": coeficientes[indice]
    })

for indice in indices_negativos:
    palavras_influentes.append({
        "palavra": palavras[indice],
        "sentimento": classes[0],
        "coeficiente": coeficientes[indice]
    })

influentes_df = pd.DataFrame(palavras_influentes)

influentes_df.to_csv(
    "resultados/palavras_influentes.csv",
    index=False
)

print("\nPalavras influentes:")
print(influentes_df.to_string(index=False))

print("\nArquivos salvos na pasta resultados!")
casos_dificeis_model(modelo_final)
