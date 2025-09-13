import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from io import StringIO
data = """
date,unemployment_rate
2019-01-01,3.9
2019-02-01,3.8
2019-03-01,3.8
2019-04-01,3.6
2019-05-01,3.7
2019-06-01,3.7
2019-07-01,3.7
2019-08-01,3.8
2019-09-01,3.5
2019-10-01,3.6
2019-11-01,3.5
2019-12-01,3.5
2020-01-01,3.6
2020-02-01,3.5
2020-03-01,4.4
2020-04-01,14.7
2020-05-01,13.3
2020-06-01,11.1
2020-07-01,10.2
2020-08-01,8.4
2020-09-01,7.8
2020-10-01,6.9
2020-11-01,6.7
2020-12-01,6.7
2021-01-01,6.3
2021-02-01,6.2
2021-03-01,6.0
2021-04-01,6.1
2021-05-01,5.8
2021-06-01,5.9
2021-07-01,5.4
2021-08-01,5.2
2021-09-01,4.8
2021-10-01,4.6
2021-11-01,4.2
2021-12-01,3.9
"""
df = pd.read_csv(StringIO(data))
df['date'] = pd.to_datetime(df['date'])
print("Dataset Info:")
print(df.info())
print("\nDataset Head:")
print(df.head())
plt.figure(figsize=(10,6))
sns.lineplot(data=df, x='date', y='unemployment_rate', marker='o')
plt.title('Unemployment Rate Over Time')
plt.xlabel('Date')
plt.ylabel('Unemployment Rate (%)')
plt.grid(True)
plt.show()
covid_start = pd.to_datetime('2020-03-01')
plt.figure(figsize=(10,6))
sns.lineplot(data=df, x='date', y='unemployment_rate', marker='o', label='Unemployment Rate')
plt.axvline(x=covid_start, color='red', linestyle='--', label='COVID-19 Start')
plt.title('Unemployment Rate Before and After COVID-19')
plt.xlabel('Date')
plt.ylabel('Unemployment Rate (%)')
plt.legend()
plt.grid(True)
plt.show()
df['month'] = df['date'].dt.month
plt.figure(figsize=(10,6))
sns.boxplot(data=df, x='month', y='unemployment_rate')
plt.title('Seasonal Variation of Unemployment Rate')
plt.xlabel('Month')
plt.ylabel('Unemployment Rate (%)')
plt.grid(True)
plt.show()
mean_before_covid = df[df['date'] < covid_start]['unemployment_rate'].mean()
mean_after_covid = df[df['date'] >= covid_start]['unemployment_rate'].mean()
print(f"\nAverage Unemployment Rate Before COVID-19: {mean_before_covid:.2f}%")
print(f"Average Unemployment Rate After COVID-19: {mean_after_covid:.2f}%")
