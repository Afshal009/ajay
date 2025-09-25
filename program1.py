import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import os
#step1:load the california housing dataset from directory
file_path=r"C:\housing.csv"
if os.path.exists(file_path):
    housing_df=pd.read_csv(file_path)
    print("\n dataset loaded successfully!")
else:
    print(f"\nError:file not found at{file_path}")
    exit()
numerical_features=housing_df.select_dtypes(include=[np.number]).columns
plt.figure(figsize=(15,10))
for i,feature in enumerate(numerical_features):
    plt.subplot(3,3,i+1)
    sns.histplot(housing_df[feature],kde=True,bins=30,color='blue')
    plt.title(f'Distribution of {feature}')
    plt.tight_layout()
    plt.show()
    plt.figure(figsize=(15,10))
for i,feature in enumerate(numerical_features):
    plt.subplot(3,3,i+1)
    sns.boxplot(x=housing_df[feature],color='orange')
    plt.title(f'box plot of{feature}')
    plt.tight_layout()
    plt.show()
    print("/n outlies detection:")
    outliers_summary={}
for feature in numerical_features:
    Q1=housing_df[feature].quatile(0.25)
    Q3=housing_df[feature].quatile(0.75)
    IQR=Q3-Q1
    lower_bound=Q1-1.5*IQR
    upper_bound=Q3+1.5*IQR
    outliers=housing_df[(housing_df[feature]<lower_bound)|(housing_df[feature]>upper_bound)]
    outliers_summary[feature]=len(outliers)
    print(f"{feature}:{len(outliers)}outliers")
    print("\n Dataset summary:")
    print(housing_df.describe())
            