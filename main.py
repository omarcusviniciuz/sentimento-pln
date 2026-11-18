import pandas as pd
import re

from sklearn.model_selection import train_test_split, StratifiedKFold, cross_validate
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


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


import pandas as pd
import re

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score


df = pd.read_csv("data/Avaliacoes.csv")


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

resultados = []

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

    
    modelo.fit(X_train, y_train)

  
    previsoes = modelo.predict(X_test)

    
    tamanho_vocabulario = len(
        modelo.named_steps["vetorizador"].vocabulary_
    )

  
    acuracia = accuracy_score(y_test, previsoes)

    resultados.append({
        "Configuração": nome,
        "Stopwords removidas": remover,
        "Vetorizador": tipo_vetorizador.__name__,
        "Vocabulário": tamanho_vocabulario,
        "Acurácia": acuracia
    })

tabela_resultados = pd.DataFrame(resultados)

print(tabela_resultados.to_string(index=False))



