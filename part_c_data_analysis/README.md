# Part C – Data Analysis Mini Project

## Dataset: Titanic Passenger Data

The **Titanic dataset** contains information about passengers aboard the RMS Titanic, which sank on April 15, 1912. It is one of the most widely used datasets for learning data analysis and machine learning.

### Dataset Columns

| Column      | Description                                      |
|-------------|--------------------------------------------------|
| PassengerId | Unique identifier for each passenger             |
| Survived    | 0 = No, 1 = Yes (target variable)              |
| Pclass      | Ticket class (1 = 1st, 2 = 2nd, 3 = 3rd)        |
| Name        | Passenger name                                   |
| Sex         | Gender (male/female)                             |
| Age         | Age in years                                     |
| SibSp       | Number of siblings/spouses aboard                |
| Parch       | Number of parents/children aboard                |
| Ticket      | Ticket number                                    |
| Fare        | Passenger fare                                   |
| Cabin       | Cabin number                                     |
| Embarked    | Port of embarkation (C = Cherbourg, Q = Queenstown, S = Southampton) |

**Source:** [Data Science Dojo – Titanic Dataset](https://github.com/datasciencedojo/datasets)

---

## Data Cleaning Process

1. **Age** – Missing values (~20%) were filled with the **median age** (robust to outliers from infants and elderly passengers).
2. **Embarked** – Missing values (2 rows) were filled with the **mode** (most common port: Southampton).
3. **Cabin** – Column was **dropped** because ~77% of values were missing, making it unreliable for analysis.
4. **Survived** – Rows with missing survival status were **removed** (target variable must be complete).

After cleaning, the dataset retained all meaningful columns with no missing values in key fields.

---

## Analysis Performed

### Summary Statistics
- Descriptive statistics for numerical columns (Age, Fare, SibSp, Parch)
- Overall survival rate
- Survival rates grouped by passenger class and gender

### Exploratory Data Analysis (EDA)
- Survival count (how many survived vs. did not)
- Survival breakdown by gender
- Survival breakdown by passenger class
- Age distribution comparing survivors and non-survivors

Visualizations are saved to `output/titanic_eda.png`.

---

## Key Findings

1. **Overall survival rate** is approximately **38%** – roughly 1 in 3 passengers survived.
2. **Gender was a major factor** – Women had a significantly higher survival rate (~74%) compared to men (~19%), reflecting the "women and children first" evacuation policy.
3. **Passenger class mattered** – 1st class passengers had the highest survival rate (~63%), while 3rd class had the lowest (~24%), likely due to proximity to lifeboats and deck access.
4. **Age patterns** – Children and younger passengers in 1st/2nd class had better survival chances.
5. **Fare correlation** – Higher fares (associated with 1st class) correlated with higher survival rates.

---

## How to Run

```bash
# Install dependencies (from project root)
pip install -r requirements.txt

# Run the analysis
python part_c_data_analysis/titanic_analysis.py
```

### Output Files
- `data/titanic.csv` – Raw dataset (auto-downloaded on first run)
- `output/titanic_cleaned.csv` – Cleaned dataset
- `output/titanic_eda.png` – EDA visualization charts
