# 📊 Sales Analytics Dashboard

An interactive Sales Analytics Dashboard built using Python, Pandas, Plotly and Streamlit to analyze business sales performance, profitability, customer segments and product trends.

## 🚀 Project Overview

This project analyzes retail sales data and presents important business metrics through an interactive dashboard. Users can filter data by region, product category and year to explore business performance.

## ✨ Key Features

- Interactive dashboard with region, category and year filters.
- KPI cards for total sales, profit, orders, customers and profit margin.
- Monthly sales trend analysis.
- Category-wise sales analysis.
- Region-wise profit analysis.
- Customer segment analysis.
- Discount and profitability analysis.
- Top 10 best-selling products.
- Automatic business insights.
- Filtered sales data download as CSV.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- Matplotlib
- OpenPyXL

## 📸 Dashboard Screenshots

### 1. Dashboard Overview

![Dashboard Overview](screenshots/dashboard_overview.png)

### 2. Sales Analysis

![Sales Analysis](screenshots/sales_analysis.png)

### 3. Business Insights

![Business Insights](screenshots/business_insights.png)

## 📂 Project Structure

```text
Sales_Analytics_Dashboard/
│
├── Data/
├── screenshots/
│   ├── dashboard_overview.png
│   ├── sales_analysis.png
│   └── business_insights.png
│
├── app.py
├── data_cleaning.py
├── eda.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 📊 Dataset

This project uses the Sample Superstore dataset containing 9,994 sales records and 21 columns.

The dataset is not included in this repository. Download it separately from:

[Sample Superstore Dataset – Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)

Place the CSV files inside the `Data/` folder before running the project.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Sales_Analytics_Dashboard
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Prepare the dataset

Place the original file inside:

```text
Data/Sample - Superstore.csv
```

### 6. Run data cleaning

```bash
python data_cleaning.py
```

### 7. Run exploratory data analysis

```bash
python eda.py
```

### 8. Launch the dashboard

```bash
python -m streamlit run app.py
```

## 📈 Key Findings

Based on the full dataset:

- Total Sales: $2,297,200.86
- Total Profit: $286,397.02
- Total Orders: 5,009
- Total Customers: 793
- Profit Margin: 12.47%
- Highest Sales Category: Technology
- Most Profitable Region: West
- Top Customer Segment: Consumer

## 👩‍💻 Author

**Spandana**

Data Science | Python | Data Analytics | Machine Learning

[GitHub Profile](https://github.com/spandana-aner-ds/)
