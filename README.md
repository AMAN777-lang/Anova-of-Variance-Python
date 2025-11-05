# 📊 One-Way ANOVA Analysis in Python

This project demonstrates a complete one-way ANOVA (Analysis of Variance) workflow using Python. It compares three independent groups to determine if there are statistically significant differences between their means.

## 🔧 Tools & Libraries Used

- **NumPy** – numerical operations  
- **SciPy** – statistical testing (`f_oneway`)  
- **Pandas** – data manipulation  
- **Seaborn** & **Matplotlib** – data visualization  
- **Statsmodels** – ANOVA modeling and residual diagnostics  

## 📁 Project Structure

- **Data Setup**: Three sample groups with numerical scores  
- **ANOVA Test**: Using `scipy.stats.f_oneway()`  
- **Interpretation**: Based on p-value threshold (0.05)  
- **Visualization**:
  - Boxplot for group comparison
  - Histogram of residuals
  - Q-Q plot for normality check

## 📈 Output Highlights

- F-statistic and p-value for group comparison  
- Visual confirmation of group spread and residual distribution  
- Model diagnostics to validate ANOVA assumptions

## 🧪 When to Use ANOVA

Use one-way ANOVA when:
- You have **3 or more independent groups**
- The dependent variable is **continuous**
- You want to test if **group means differ significantly**

## 🚀 How to Run

1. Clone the repository  
2. Open the Jupyter Notebook  
3. Run all cells to see statistical results and plots

