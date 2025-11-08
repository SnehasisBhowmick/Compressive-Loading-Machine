import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_excel('utm_data.xlsx')
print(df.head())

#sns.barplot(data=df, x=df['Weight'], y=df['percentage_error'])
#sns.boxplot(data=df, x=df['Weight'], y=df['percentage_error'], palette='Set2')
#sns.lineplot(data=df, x=df['Weight'], y=df['percentage_error'])
#sns.kdeplot(data=df, x=df['Weight'], y=df['percentage_error'])
sns.pairplot(data=df)
#sns.displot(data=df, x=df['Weight'], y=df['percentage_error'], hue=df['Weight'])
'''g = sns.PairGrid(df)
g.map_upper(sns.histplot)
g.map_lower(sns.kdeplot, fill=True)
g.map_diag(sns.histplot, kde=True)'''
plt.show()