import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os
file_path=r"C:\Users\dell 8\Downloads\archive\housing.csv"
if os.path.exists(file_path):
    data=pd.read_csv(file_path)
else:
    print(f"file not found:{file_path}")
    exit()
correlation_matrix=data.corr(numeric_only=True)
plt.figure(figsize=(10,8))
sns.heatmap(correlation_matrix,annot=True,cmap='coolwarm',fmt='.2f',linewidths=0.5)
plt.title("correlation matrix of california housing features')")
plt.show()
sns.pairplot(data,diag_kind='kde',plot_kws={'alpha':0.5})
plt.suptitle('pair plot of california housing features',y=1.02)
plt.show()