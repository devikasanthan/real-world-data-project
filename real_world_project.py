import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv('diabetes.csv')

# Dataset Information
print("Dataset Information:")
print(df.info())

# Statistical Summary
print("\nStatistical Summary:")
print(df.describe())

# Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Visualization 1: Outcome Count
plt.figure(figsize=(6,4))
df['Outcome'].value_counts().plot(kind='bar')
plt.title('Diabetes Outcome Count')
plt.xlabel('Outcome')
plt.ylabel('Count')
plt.show()

# Visualization 2: Age Distribution
plt.figure(figsize=(6,4))
df['Age'].plot(kind='hist', bins=15)
plt.title('Age Distribution')
plt.xlabel('Age')
plt.ylabel('Frequency')
plt.show()

# Visualization 3: Glucose Distribution
plt.figure(figsize=(6,4))
df['Glucose'].plot(kind='hist', bins=15)
plt.title('Glucose Distribution')
plt.xlabel('Glucose')
plt.ylabel('Frequency')
plt.show()

# Visualization 4: BMI Distribution
plt.figure(figsize=(6,4))
df['BMI'].plot(kind='hist', bins=15)
plt.title('BMI Distribution')
plt.xlabel('BMI')
plt.ylabel('Frequency')
plt.show()

# Visualization 5: Correlation Heatmap
plt.figure(figsize=(10,8))
sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.show()

# Visualization 6: Glucose vs BMI Scatter Plot
plt.figure(figsize=(6,4))
plt.scatter(df['Glucose'], df['BMI'])
plt.title('Glucose vs BMI')
plt.xlabel('Glucose')
plt.ylabel('BMI')
plt.show()

# Visualization 7: Glucose Box Plot
plt.figure(figsize=(6,4))
df.boxplot(column='Glucose')
plt.title('Glucose Box Plot')
plt.show()

# Conclusion
print("\nConclusion:")
print("1. The dataset contains information related to diabetes diagnosis.")
print("2. Glucose level shows a strong relationship with diabetes outcome.")
print("3. BMI and Age may also influence diabetes risk.")
print("4. Correlation analysis helps identify important features.")
print("5. Visualizations provide insights into data distribution and patterns.")