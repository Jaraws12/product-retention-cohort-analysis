## 🚀 Project Overview

Retention is one of the most important metrics for product-led growth.

This project answers questions such as:

- How well do users return after signup?
- At which weeks do we lose the most users?
- Are newer cohorts retaining better than older ones?

We perform **weekly cohort retention analysis** and visualize the results using a heatmap.

---

## 🧠 Key Objectives

- Generate realistic product usage event data.
- Build a clean analytical data model.
- Perform cohort retention analysis using SQL.
- Visualize retention trends over time.
- Extract actionable product insights.

---

## 🗂️ Project Structure

```text
product-retention-cohort-analysis/
│
├── data/
│   ├── raw/
│   │   └── retention.db
│   └── processed/
│
├── notebooks/
│   └── 01_retention_cohort.ipynb
│
├── sql/
│   └── 01_cohort_retention.sql
│
├── src/
│   └── generate_events.py
│
├── reports/
│   └── report.md
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Tech Stack

- Python 3.13
- SQLite
- SQL
- Pandas
- Seaborn & Matplotlib
- Jupyter Notebook
- VS Code

---

## ▶️ How to Run the Project

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd product-retention-cohort-analysis
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Generate the dataset

```bash
python src/generate_events.py
```

### 5. Run the analysis

Open and execute:

```text
notebooks/01_retention_cohort.ipynb
```

---

## 📈 Key Analysis Performed

- Weekly signup cohort identification.
- Active users by cohort and week.
- Weekly retention rate calculation.
- Cohort retention matrix generation.
- Retention heatmap visualization.

---

## 🔍 Key Insights

- Strong **Week-1 retention** across all cohorts.
- Significant drop in user retention between **Weeks 3–6**.
- Later cohorts demonstrate slightly better retention.
- Long-term retention stabilizes around **10–15%**.

The **largest retention leakage** occurs during the early stages of the user lifecycle.

---

## 💡 Product Recommendations

Based on the cohort retention analysis:

- Improve the onboarding experience during the first 7 days.
- Introduce targeted engagement nudges between Weeks 2–4.
- Launch re-engagement campaigns for users showing early churn signals.
- Monitor cohort retention weekly to identify product engagement regressions.

---

## 🧪 Data Notes

- All data is synthetically generated.
- No real user data is used.
- The dataset is designed to simulate realistic SaaS product usage patterns.

---

## 📌 Why This Project Matters

This project demonstrates:

- Practical product analytics and retention analysis.
- Strong SQL and Python integration.
- Ability to transform raw event data into meaningful insights.
- Cohort analysis and data visualization.
- Translating analytical findings into actionable product recommendations.

This project reflects analytical workflows commonly used by **Product Analysts, Data Analysts, and Growth Analysts**.

---

## 👤 Author

**SWARAJ KUMAR SAHOO**  
Data Analytics | Product Analytics | Data Science

GitHub: https://github.com/Jaraws12
