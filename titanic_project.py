"""
Titanic End-to-end example script
Covers: Data collection, cleaning, EDA, visualization, and a simple predictive model.
Run with: python titanic_project.py
"""

# What you'll learn at each step is described before the code blocks.

import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Ensure plots directory
os.makedirs('plots', exist_ok=True)

# -----------------
# Task 1: Data Collection & Understanding
# Learn: how to load datasets, inspect shape, dtypes, and basic statistics
# -----------------
print('\n--- TASK 1: Data Collection & Understanding ---')
# seaborn provides a cleaned Titanic dataset for learning
df = sns.load_dataset('titanic')
print('Dataset shape:', df.shape)
print('\nColumns and dtypes:')
print(df.dtypes)
print('\nFirst 5 rows:')
print(df.head())
print('\nBasic describe():')
print(df.describe(include='all'))

# -----------------
# Task 2: Data Cleaning & Preprocessing
# Learn: handling missing values, encoding categorical variables
# -----------------
print('\n--- TASK 2: Data Cleaning & Preprocessing ---')
# Inspect missing values
print('\nMissing values per column:')
print(df.isnull().sum())

# Simple cleaning strategy for demonstration
# Keep a subset of useful columns
cols = ['survived','pclass','sex','age','sibsp','parch','fare','embarked']
df2 = df[cols].copy()

# Fill missing 'age' with median, 'embarked' with mode
df2['age'] = df2['age'].fillna(df2['age'].median())
df2['embarked'] = df2['embarked'].fillna(df2['embarked'].mode()[0])

# Encode categorical variables
df2['sex'] = df2['sex'].map({'male':0,'female':1})
df2 = pd.get_dummies(df2, columns=['embarked'], drop_first=True)

print('\nAfter cleaning, missing values:')
print(df2.isnull().sum())
print('\nSample after cleaning:')
print(df2.head())

# -----------------
# Task 3: Exploratory Data Analysis (EDA)
# Learn: summary stats, correlations, target distributions
# -----------------
print('\n--- TASK 3: Exploratory Data Analysis (EDA) ---')
print('\nSurvived value counts:')
print(df2['survived'].value_counts())

print('\nCorrelation with target:')
print(df2.corr()['survived'].sort_values(ascending=False))

# -----------------
# Task 4: Data Visualization
# Learn: create charts to communicate insights
# -----------------
print('\n--- TASK 4: Data Visualization ---')
plt.figure(figsize=(6,4))
sns.countplot(x='survived', data=df2)
plt.title('Survival counts')
plt.savefig('plots/survival_counts.png')
plt.close()

plt.figure(figsize=(6,4))
sns.histplot(df2['age'], kde=True)
plt.title('Age distribution')
plt.savefig('plots/age_distribution.png')
plt.close()

plt.figure(figsize=(6,4))
sns.boxplot(x='pclass', y='fare', data=df2)
plt.title('Fare by Pclass')
plt.savefig('plots/fare_by_pclass.png')
plt.close()

print('Saved plots to /plots')

# -----------------
# Task 5: Predictive Model or Insight Project
# Learn: train/test split, simple model training, evaluation
# -----------------
print('\n--- TASK 5: Predictive Model (RandomForest) ---')
X = df2.drop(columns=['survived'])
y = df2['survived']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f'Accuracy on test set: {acc:.3f}')
print('\nClassification Report:')
print(classification_report(y_test, y_pred))

cm = confusion_matrix(y_test, y_pred)
print('\nConfusion Matrix:')
print(cm)

# Feature importances
importances = pd.Series(model.feature_importances_, index=X.columns).sort_values(ascending=False)
print('\nFeature importances:')
print(importances)

# Save feature importances plot
plt.figure(figsize=(6,4))
sns.barplot(x=importances.values, y=importances.index)
plt.title('Feature Importances')
plt.tight_layout()
plt.savefig('plots/feature_importances.png')
plt.close()

print('\nAll done. Review the `plots` directory and the printed outputs for insights.')
