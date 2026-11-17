import pandas as pd
import re

df = pd.read_csv("data/Avaliacoes.csv")

print(df.head())
print(len(df))
print(df["sentimento"].value_counts())
print(df["sentimento"].value_counts(normalize=True) * 100)

stopwords = [
    "a", "o", "as", "os",
    "um", "uma", "uns", "umas",
    "de", "do", "da", "dos", "das",
    "em", "no", "na", "nos", "nas",
    "para", "por", "com",
    "e", "ou", "que"
]

def tratar_texto(texto):
    texto = texto.lower()
    texto = re.sub(r"[^a-zA-Z0-9\s]", "", texto)
    palavras = texto.split()
    palavras = [palavra for palavra in palavras if palavra not in stopwords]
    return " ".join(palavras)