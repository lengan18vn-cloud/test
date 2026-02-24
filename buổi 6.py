import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

CSV_path = 'C:\Users\LeNgan\Downloads\baitapvn_pandas\hocsinh.csv'
df = pd.read_csv(CSV_PATH, index_col=0)
print(df)