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

def tratar_texto(texto, remover_stopwords=True):
    texto = texto.lower()
    palavras = re.findall(r"[a-záàâãéêíóôõúçü]+", texto)
    if remover_stopwords:
        palavras = [p for p in palavras if p not in stopwords]

        return " ".join(palavras)

    
    def frase = "NÃO gostei do produto! Custou R$ 150,00."

print(tratar_texto(frase))
print(tratar_texto(frase, remover_stopwords=False))