import pandas as pd
import re
from transformers import MarianMTModel, MarianTokenizer

df_origin = pd.read_csv('train_real.csv')

df = df_origin[["body", "label"]]

df = df.head(20)

print(df)