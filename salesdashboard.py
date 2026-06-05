import streamlit as st
import pandas as pd
import plotly.express as px

# Page Config
st.set_page_config(
    page_title="Sales & Revenue Dashboard",
    layout="wide"
)

st.title("📊 Sales & Revenue Analysis Dashboard")

# Upload Dataset
uploaded_file = st.file_uploader(
    "Sample - Superstore",
    type=["csv"]
)

if uploaded_file:

    # Read Dataset
    df = pd.read_csv(uploaded_file, encoding="latin1")

    # Convert Date
    df["Order Date"] = pd.to_datetime(df["Order Date"])

    # Sidebar Filters
    st.sidebar.header("Filters")

    region = st.sidebar.multiselect(
        "Region",
        options=df["Region"].unique(),
        default=df["Region"].unique()
    )

    category = st.sidebar.multiselect(
        "Category",
        options=df["Category"].unique(),
        default=df["Category"].unique()
    )

    segment = st.sidebar.multiselect(
        "Segment",
        options=df["Segment"].unique(),
        default=df["Segment"].unique()
    )

    filtered_df = df[
        (df["Region"].isin(region))
        & (df["Category"].isin(category))
        & (df["Segment"].isin(segment))
    ]

    # KPI Calculations
    total_sales = filtered_df["Sales"].sum()
    total_profit = filtered_df["Profit"].sum()
    total_orders = filtered_df["Order ID"].nunique()

    profit_margin = (
        (total_profit / total_sales) * 100
        if total_sales > 0 else 0
    )

    # KPI Cards
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Revenue",
        f"${total_sales:,.0f}"
    )

    col2.metric(
        "Total Profit",
        f"${total_profit:,.0f}"
    )

    col3.metric(
        "Orders",
        f"{total_orders:,}"
    )

    col4.metric(
        "Profit Margin",
        f"{profit_margin:.2f}%"
    )

    st.markdown("---")

    # Revenue Trend
    revenue_trend = (
        filtered_df
        .groupby(pd.Grouper(
            key="Order Date",
            freq="M"
        ))["Sales"]
        .sum()
        .reset_index()
    )

    fig1 = px.line(
        revenue_trend,
        x="Order Date",
        y="Sales",
        title="Monthly Revenue Trend"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

    # Top Products
    top_products = (
        filtered_df
        .groupby("Product Name")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig2 = px.bar(
        top_products,
        x="Sales",
        y="Product Name",
        orientation="h",
        title="Top 10 Products by Revenue"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    # Region Analysis
    region_sales = (
        filtered_df
        .groupby("Region")["Sales"]
        .sum()
        .reset_index()
    )

    fig3 = px.pie(
        region_sales,
        names="Region",
        values="Sales",
        title="Revenue by Region"
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

    # Category Analysis
    category_sales = (
        filtered_df
        .groupby("Category")["Sales"]
        .sum()
        .reset_index()
    )

    fig4 = px.bar(
        category_sales,
        x="Category",
        y="Sales",
        title="Sales by Category"
    )

    st.plotly_chart(
        fig4,
        use_container_width=True
    )

    # Business Insights
    st.subheader("📌 Business Insights")

    top_product = (
        filtered_df.groupby("Product Name")["Sales"]
        .sum()
        .idxmax()
    )

    top_region = (
        filtered_df.groupby("Region")["Sales"]
        .sum()
        .idxmax()
    )

    top_category = (
        filtered_df.groupby("Category")["Sales"]
        .sum()
        .idxmax()
    )

    st.success(
        f"Highest Revenue Product: {top_product}"
    )

    st.success(
        f"Best Performing Region: {top_region}"
    )

    st.success(
        f"Top Category: {top_category}"
    )

else:
    st.info("Upload the Superstore CSV file to start analysis.")