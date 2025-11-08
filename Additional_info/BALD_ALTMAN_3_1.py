#Bald-Altman test for reliabitlity and limit for agreement
import pandas as pd
import numpy as np
from statistics import stdev

df = pd.DataFrame()
df1 = pd.read_csv('trial3.csv')
df2 = pd.read_excel('trial1.xlsx')

df1_ts = np.asarray(df1['settling time']) #array of settling time for dataset1
df1_sse = np.asarray(df1['sse']) #array of sse for dataset1

df2_ts = np.asarray(df2['Settling Time']) #array of settling time for dataset2
df2_sse = np.asarray(df2['Steady State Error']) #array of sse for dataset2

######################################### FOR SETTLING TIME ##################################################################

x1_2_ts_diff = [df1_ts[i]-df2_ts[i] for i in range(0,len(df2_ts))] #difference of all the Ts for corresponding weights
x1_2_ts_avg = [(df1_ts[i]+df2_ts[i])/2 for i in range(0,len(df2_ts))] #average of all the Ts for corresponding weights

x1_2_mean_ts = np.mean(x1_2_ts_diff) #Bias of the system for dataset1 and dataset2
x1_2_SD_ts = stdev(x1_2_ts_diff) #Standard Deviation of the two system responses

L_A_G_1_ts = x1_2_mean_ts + 1.96 * x1_2_SD_ts #Upper limit of Agreement limit
L_A_G_2_ts = x1_2_mean_ts - 1.96 * x1_2_SD_ts #Lower limit of Agreement limit

######################################### FOR SSE ##################################################################

x1_2_sse_diff = [df1_sse[i]-df2_sse[i] for i in range(0,len(df2_ts))] #difference of all the sse for corresponding weights
x1_2_sse_avg = [(df1_sse[i]+df2_sse[i])/2 for i in range(0,len(df2_ts))] #average of all the sse for corresponding weights
print(x1_2_sse_diff)

x1_2_mean_sse = np.mean(x1_2_sse_diff) #Bias of the system for dataset1 and dataset2
x1_2_SD_sse = stdev(x1_2_sse_diff) #Standard Deviation of the two system responses

L_A_G_1_sse = x1_2_mean_sse + 1.96 * x1_2_SD_sse #Upper limit of Agreement limit
L_A_G_2_sse = x1_2_mean_sse - 1.96 * x1_2_SD_sse #Lower limit of Agreement limit

print(L_A_G_1_sse)
print(L_A_G_2_sse)
print(x1_2_SD_sse)


import matplotlib.pyplot as plt
import seaborn as sns

df_ba = pd.DataFrame({
    'Average Settling Time': x1_2_ts_avg,
    'Difference in Settling Time': x1_2_ts_diff,
    'Average Steady State Error': x1_2_sse_avg,
    'Difference in Steady State Error': x1_2_sse_diff
})

df_ba['Agreement Zone (TS)'] = df_ba['Difference in Settling Time'].apply(
    lambda x: 'Within Limits' if L_A_G_2_ts <= x <= L_A_G_1_ts else 'Outside Limits'
)

df_ba['Agreement Zone (SSE)'] = df_ba['Difference in Steady State Error'].apply(
    lambda x: 'Within Limits' if L_A_G_2_sse <= x <= L_A_G_1_sse else 'Outside Limits'
)

palette = {'Within Limits': 'mediumseagreen', 'Outside Limits': 'orangered'}

# ========== Plot Settling Time ========== #
plt.figure(figsize=(10, 6))
sns.set(style="whitegrid")

sns.scatterplot(
    data=df_ba,
    x='Average Settling Time',
    y='Difference in Settling Time',
    hue='Agreement Zone (TS)',
    style='Agreement Zone (TS)',
    palette=palette,
    s=80,
    edgecolor='black',
    legend=False
)

plt.axhline(x1_2_mean_ts, color='blue', linewidth=2)
plt.axhline(L_A_G_1_ts, color='purple', linestyle='--', linewidth=2)
plt.axhline(L_A_G_2_ts, color='purple', linestyle='--', linewidth=2)

x_text_ts = min(x1_2_ts_avg) + (max(x1_2_ts_avg) - min(x1_2_ts_avg)) * 0.02
plt.text(x_text_ts, x1_2_mean_ts + 0.2, f'Mean Diff: {x1_2_mean_ts:.2f}', color='blue', fontsize=11)
plt.text(x_text_ts, L_A_G_1_ts + 0.2, f'Upper limit: {L_A_G_1_ts:.2f}', color='purple', fontsize=11)
plt.text(x_text_ts, L_A_G_2_ts + 0.2, f'Lower limit: {L_A_G_2_ts:.2f}', color='purple', fontsize=11)

plt.title('Bland-Altman Plot for Settling Time D3 and D1', fontsize=14, fontweight='bold')
plt.xlabel('Average Settling Time', fontsize=12)
plt.ylabel('Difference in Settling Time', fontsize=12)
plt.tight_layout()
plt.show()

# ========== Plot Steady State Error ========== #
plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=df_ba,
    x='Average Steady State Error',
    y='Difference in Steady State Error',
    hue='Agreement Zone (SSE)',
    style='Agreement Zone (SSE)',
    palette=palette,
    s=80,
    edgecolor='black',
    legend=False
)

plt.axhline(x1_2_mean_sse, color='blue', linewidth=2)
plt.axhline(L_A_G_1_sse, color='purple', linestyle='--', linewidth=2)
plt.axhline(L_A_G_2_sse, color='purple', linestyle='--', linewidth=2)

x_text_sse = min(x1_2_sse_avg) + (max(x1_2_sse_avg) - min(x1_2_sse_avg)) * 0.02
plt.text(x_text_sse, x1_2_mean_sse + 0.1, f'Mean Diff: {x1_2_mean_sse:.2f}', color='blue', fontsize=11)
plt.text(x_text_sse, L_A_G_1_sse + 0.1, f'Upper limit: {L_A_G_1_sse:.2f}', color='purple', fontsize=11)
plt.text(x_text_sse, L_A_G_2_sse + 0.1, f'Lower limit: {L_A_G_2_sse:.2f}', color='purple', fontsize=11)

plt.title('Bland-Altman Plot for Steady State Error D3 and D1', fontsize=14, fontweight='bold')
plt.xlabel('Average Steady State Error', fontsize=12)
plt.ylabel('Difference in Steady State Error', fontsize=12)
plt.tight_layout()
plt.show()