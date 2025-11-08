from statistics import stdev
import pandas as pd
import numpy as np

df = pd.read_excel('trial1.xlsx')
print(df['Settling Time'])
df_ts = np.asarray(df['Settling Time'])
df_sse = np.array(df['Steady State Error'])

with open("standard_dev.txt","w") as file:
    file.write(f"Standard deviation of trial 1 dataset for settling time is {stdev(df_ts)}\n")
    file.write(f"Standard deviation of trial 1 dataset for steady state error is {stdev(df_sse)}")
