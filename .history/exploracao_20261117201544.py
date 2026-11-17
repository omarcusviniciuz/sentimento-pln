import pandas as pd

print(len(df))
print(df["sentimento"].value_counts())
print(df["sentimento"].value_counts(normalize=True) * 100)