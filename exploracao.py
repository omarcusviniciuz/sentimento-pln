import pandas as pd
import re

df = pd.read_csv("data/Avaliacoes.csv")

print(df.head())
print(len(df))
print(df["sentimento"].value_counts())
print(df["sentimento"].value_counts(normalize=True) * 100)



