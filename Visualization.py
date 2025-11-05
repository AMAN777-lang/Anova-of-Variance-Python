import numpy as np
import pandas as pd
import scipy.stats as stats
import seaborn as sns
import matplotlib.pyplot as plt
import statsmodels.api as sm
from statsmodels.formula.api import ols

# Create DataFrame with renamed columns (no spaces)
data = pd.DataFrame({
    'Battery_Type': ['A'] * 5 + ['B'] * 5 + ['C'] * 5,  # Renamed column
    'Mileage': [120, 125, 118, 122, 124, 
                130, 128, 135, 132, 129, 
                140, 138, 142, 145, 143]
})

# Perform ANOVA
model = ols('Mileage ~ C(Battery_Type)', data=data).fit()  # Use renamed column
anova_table = sm.stats.anova_lm(model, typ=2)

# Print ANOVA results
print(anova_table)

# Visualization 1: Boxplot of mileage by battery type
plt.figure(figsize=(8, 5))
sns.boxplot(x='Battery_Type', y='Mileage', data=data, palette='Set2')
plt.title('Mileage Distribution by Battery Type')
plt.xlabel('Battery Type')
plt.ylabel('Mileage (km per charge)')
plt.show()

# Visualization 2: Residual Plot
residuals = model.resid
plt.figure(figsize=(8, 5))
sns.residplot(x=model.fittedvalues, y=residuals, lowess=True, line_kws={'color': 'red'})
plt.axhline(0, linestyle='dashed', color='black')
plt.title('Residual Plot')
plt.xlabel('Fitted Values')
plt.ylabel('Residuals')
plt.show()

# Visualization 3: Q-Q Plot for Normality Check
sm.qqplot(residuals, line='s')
plt.title('Q-Q Plot of Residuals')
plt.show()

# Visualization 4: Histogram of Residuals
plt.figure(figsize=(8, 5))
sns.histplot(residuals, bins=10, kde=True)
plt.title('Histogram of Residuals')
plt.xlabel('Residuals')
plt.ylabel('Frequency')
plt.show()


 