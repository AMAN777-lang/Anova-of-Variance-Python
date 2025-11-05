import numpy as np
import scipy.stats as stats
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import statsmodels.api as sm
from statsmodels.formula.api import ols

# Sample data: Three groups
group1 = [23, 45, 56, 67, 78, 89, 90]
group2 = [12, 34, 45, 56, 67, 78, 89]
group3 = [10, 30, 40, 50, 60, 70, 80]

# Perform one-way ANOVA
f_stat, p_value = stats.f_oneway(group1, group2, group3)

# Print results
print(f"F-statistic: {f_stat}")
print(f"P-value: {p_value}")

# Interpretation
if p_value < 0.05:
    print("Reject the null hypothesis (Significant difference between groups).")
else:
    print("Fail to reject the null hypothesis (No significant difference between groups).")

# Convert data to DataFrame for visualization
data = pd.DataFrame({
    'score': group1 + group2 + group3,
    'group': ['A'] * len(group1) + ['B'] * len(group2) + ['C'] * len(group3)
})

# Boxplot for group comparison
plt.figure(figsize=(8, 5))
sns.boxplot(x='group', y='score', data=data, palette='coolwarm')
plt.title("Boxplot of Different Groups")
plt.xlabel("Groups")
plt.ylabel("Scores")
plt.grid(True)
plt.show()

# Fit the ANOVA model for residual analysis
model = ols('score ~ C(group)', data=data).fit()
residuals = model.resid

# Residuals plot
plt.figure(figsize=(8, 5))
sns.histplot(residuals, kde=True, bins=10, color='blue')
plt.title("Residuals Distribution")
plt.xlabel("Residuals")
plt.ylabel("Frequency")
plt.grid(True)
plt.show()

# Q-Q Plot for normality check of residuals
sm.qqplot(residuals, line='s')
plt.title("Q-Q Plot of Residuals")
plt.grid(True)
plt.show()


