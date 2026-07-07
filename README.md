# Task 04 – NumPy & Pandas for Data Analysis

**PKCERT AI & Software Development Internship**

---

## Project Structure

```
Task_4/
├── part_a_numpy_fundamentals.py    # Part A – NumPy (40 marks)
├── part_b_pandas_fundamentals.py   # Part B – Pandas (30 marks)
├── part_c_data_analysis/           # Part C – Mini Project (30 marks)
│   ├── titanic_analysis.py
│   ├── data/                       # Titanic CSV dataset
│   └── output/                     # Cleaned data & EDA charts
├── requirements.txt
└── README.md
```

---

## Setup & How to Run

```bash
pip install -r requirements.txt

python part_a_numpy_fundamentals.py
python part_b_pandas_fundamentals.py
python part_c_data_analysis/titanic_analysis.py
```

---

## Part A – NumPy Fundamentals (40 Marks)

Covers array creation, indexing/slicing/reshaping, broadcasting, vectorization vs Python loops, and linear algebra (dot product, matrix multiplication, transpose, inverse).

**File:** `part_a_numpy_fundamentals.py`

---

## Part B – Pandas Fundamentals (30 Marks)

Covers Series and DataFrames, indexing/filtering/sorting, `groupby` aggregation, and merging/joining DataFrames.

**File:** `part_b_pandas_fundamentals.py`

---

## Part C – Data Analysis Mini Project (30 Marks)

**File:** `part_c_data_analysis/titanic_analysis.py`

The README below documents the dataset, cleaning process, analysis, and findings as required by the task.

---

### 1. Dataset Description

The project uses the **Titanic dataset**, a public CSV dataset containing information about passengers aboard the RMS Titanic, which sank on April 15, 1912.

| Detail | Value |
|--------|-------|
| **Source** | [Data Science Dojo – Titanic Dataset](https://github.com/datasciencedojo/datasets) |
| **Total records** | 891 passengers |
| **Total columns** | 12 (before cleaning) |
| **Format** | CSV |

**Columns in the dataset:**

| Column | Description |
|--------|-------------|
| PassengerId | Unique identifier for each passenger |
| Survived | Whether the passenger survived (0 = No, 1 = Yes) |
| Pclass | Ticket class (1 = 1st, 2 = 2nd, 3 = 3rd) |
| Name | Passenger name |
| Sex | Gender (male / female) |
| Age | Age in years |
| SibSp | Number of siblings or spouses aboard |
| Parch | Number of parents or children aboard |
| Ticket | Ticket number |
| Fare | Passenger fare paid |
| Cabin | Cabin number |
| Embarked | Port of embarkation (C = Cherbourg, Q = Queenstown, S = Southampton) |

---

### 2. Data Cleaning Process

The Python application reads the CSV and handles missing values as follows:

**Missing values before cleaning:**

| Column | Missing Count |
|--------|---------------|
| Age | 177 (~20%) |
| Cabin | 687 (~77%) |
| Embarked | 2 |
| All other columns | 0 |

**Cleaning steps applied:**

1. **Age** – Missing values were filled with the **median age (28 years)**. Median was chosen because it is not affected by extreme values (very young or very old passengers).
2. **Embarked** – Missing values (2 rows) were filled with the **mode (Southampton – "S")**, the most common embarkation port.
3. **Cabin** – This column was **dropped** because 77% of values were missing, making it unreliable for analysis.
4. **Survived** – Any rows with a missing survival value were **removed**, since this is the main target variable and must be complete.

**Result after cleaning:**
- Shape: 891 rows × 11 columns
- No missing values remain in any column

The cleaned dataset is saved to `part_c_data_analysis/output/titanic_cleaned.csv`.

---

### 3. Analysis Performed

The application performs the following analysis using Pandas and Matplotlib/Seaborn:

**Summary Statistics**
- Descriptive statistics (`describe()`) for numerical columns: Age, Fare, SibSp, Parch
- Overall survival rate across all passengers
- Survival rate grouped by passenger class (Pclass)
- Survival rate grouped by gender (Sex)

**Exploratory Data Analysis (EDA)**
- Count of survivors vs non-survivors
- Survival breakdown by gender
- Survival breakdown by passenger class
- Age distribution comparing survivors and non-survivors

**Visualizations generated** (saved to `part_c_data_analysis/output/titanic_eda.png`):
1. Survival count bar chart
2. Survival by gender (grouped bar chart)
3. Survival by passenger class (grouped bar chart)
4. Age distribution histogram with survival overlay

---

### 4. Key Findings

1. **Overall survival rate is 38.4%** – Only about 1 in 3 passengers survived the disaster.

2. **Gender had a major impact on survival:**
   - Female survival rate: **74.2%**
   - Male survival rate: **18.9%**
   - This reflects the "women and children first" evacuation policy used during the disaster.

3. **Passenger class strongly affected survival chances:**
   - 1st class: **63.0%** survival rate
   - 2nd class: **47.3%** survival rate
   - 3rd class: **24.2%** survival rate
   - Higher-class passengers were closer to lifeboats and had better deck access.

4. **Age patterns** – Younger passengers, especially in 1st and 2nd class, had relatively better survival chances.

5. **Fare and class correlation** – Higher fares (linked to 1st class tickets) were associated with higher survival rates. Average fare across all passengers was **$32.20**, and average age was **29.4 years**.

---

## Author

Muhammad Raza

PKCERT Internship – Task 04 Submission
