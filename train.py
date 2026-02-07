import numpy as np 
import pandas as pd
loc="data/USA_Housing.csv"
df=pd.read_csv(loc)
df.head()
print(df.head())
print(df.describe())


