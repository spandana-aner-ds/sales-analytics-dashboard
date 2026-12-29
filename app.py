
import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    [data-testid="stMetric"] {
        background-color: #172554;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #334155;
    }

    h1 {
        color: #60A5FA;
    }
</style>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv(
        "Data/cleaned_sales_data.csv",
        parse_dates=["Order Date", "Ship Date"]
    )
    return df

df = load_data()

# Dashboard title
st.title("📊 Sales Analytics Dashboard")
st.markdown("Analyze sales, profit, customers and product performance.")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

regions = ["All"] + sorted(df["Region"].dropna().unique().tolist())
selected_region = st.sidebar.selectbox(
    "Select Region", regions, index=0
)
categories = ["All"] + sorted(df["Category"].dropna().unique().tolist())
selected_category = st.sidebar.selectbox(
    "Select Category", categories, index=0
)

years = sorted(df["Order Date"].dt.year.unique().tolist())
selected_year = st.sidebar.selectbox(
    "Select Year", ["All"] + years, index=0
)

# Apply filters
filtered_df = df.copy()

if selected_region != "All":
    filtered_df = filtered_df[filtered_df["Region"] == selected_region]

if selected_category != "All":
    filtered_df = filtered_df[filtered_df["Category"] == selected_category]

if selected_year != "All":
    filtered_df = filtered_df[
        filtered_df["Order Date"].dt.year == selected_year
    ]

# Stop if no data is available
if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()

# Calculate KPIs
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()
total_customers = filtered_df["Customer ID"].nunique()
profit_margin = (
    (total_profit / total_sales) * 100
    if total_sales != 0 else 0
)
# KPI cards
st.subheader("Business Overview")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Total Orders", f"{total_orders:,}")
col4.metric("Total Customers", f"{total_customers:,}")
col5.metric("Profit Margin", f"{profit_margin:.2f}%")
st.divider()

# Monthly sales trend
st.subheader("Monthly Sales Trend")

monthly_sales = (
    filtered_df
    .assign(Month=filtered_df["Order Date"].dt.to_period("M").astype(str))
    .groupby("Month", as_index=False)["Sales"]
    .sum()
)

fig_monthly = px.line(
    monthly_sales,
    x="Month",
    y="Sales",
    markers=True,
    title="Monthly Revenue Trend"
)

st.plotly_chart(fig_monthly, use_container_width=True)

# Category and region charts
col1, col2 = st.columns(2)

with col1:
    st.subheader("Sales by Category")

    category_sales = (
        filtered_df.groupby("Category", as_index=False)["Sales"]
        .sum()
    )

    fig_category = px.bar(
        category_sales,
        x="Category",
        y="Sales",
        color="Category",
        title="Category-wise Sales"
    )

    st.plotly_chart(fig_category, use_container_width=True)

with col2:
    st.subheader("Profit by Region")

    region_profit = (
        filtered_df.groupby("Region", as_index=False)["Profit"]
        .sum()
    )

    fig_region = px.bar(
        region_profit,
        x="Region",
        y="Profit",
        color="Region",
        title="Region-wise Profit"
    )

    st.plotly_chart(fig_region, use_container_width=True)

# Customer Segment Analysis
st.subheader("Sales by Customer Segment")

segment_sales = (
    filtered_df.groupby("Segment", as_index=False)["Sales"]
    .sum()
)

fig_segment = px.pie(
    segment_sales,
    names="Segment",
    values="Sales",
    hole=0.45,
    title="Sales Distribution by Customer Segment"
)

st.plotly_chart(fig_segment, use_container_width=True)

# Discount Analysis
st.subheader("Discount Analysis")

discount_analysis = (
    filtered_df.groupby("Discount", as_index=False)
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum")
    )
    .sort_values("Discount")
)

fig_discount = px.bar(
    discount_analysis,
    x="Discount",
    y=["Total_Sales", "Total_Profit"],
    barmode="group",
    title="Sales and Profit by Discount Level",
    labels={
        "value": "Amount ($)",
        "Discount": "Discount Rate",
        "variable": "Metric"
    }
)

st.plotly_chart(fig_discount, use_container_width=True)

# Business Insights
st.subheader("💡 Business Insights")

best_category = (
    filtered_df.groupby("Category")["Sales"]
    .sum()
    .idxmax()
)

best_region = (
    filtered_df.groupby("Region")["Profit"]
    .sum()
    .idxmax()
)

best_segment = (
    filtered_df.groupby("Segment")["Sales"]
    .sum()
    .idxmax()
)

best_product = (
    filtered_df.groupby("Product Name")["Sales"]
    .sum()
    .idxmax()
)

insight_col1, insight_col2 = st.columns(2)

with insight_col1:
    st.info(f"🏆 Highest Sales Category: {best_category}")
    st.info(f"🌍 Most Profitable Region: {best_region}")

with insight_col2:
    st.info(f"👥 Top Customer Segment: {best_segment}")
    st.info(f"📦 Best-Selling Product: {best_product}")


# Top 10 products
st.subheader("Top 10 Products by Sales")

top_products = (
    filtered_df.groupby("Product Name", as_index=False)["Sales"]
    .sum()
    .sort_values("Sales", ascending=False)
    .head(10)
    .sort_values("Sales", ascending=True)
)

fig_products = px.bar(
    top_products,
    x="Sales",
    y="Product Name",
    orientation="h",
    title="Top 10 Best-Selling Products"
)

st.plotly_chart(fig_products, use_container_width=True)

# Data table
st.subheader("Sales Data")

st.dataframe(filtered_df, use_container_width=True)

# Download filtered data
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Sales Data",
    data=csv,
    file_name="filtered_sales_data.csv",
    mime="text/csv"
)

st.caption("Sales Analytics Dashboard | Built using Python, Pandas, Plotly and Streamlit")
