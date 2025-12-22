"""
Supermarket Sales Dashboard
Interactive web dashboard for analyzing supermarket sales data
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Supermarket Sales Dashboard",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 1rem 0;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)

# Load data with caching
@st.cache_data
def load_data():
    """Load and preprocess the supermarket sales data"""
    df = pd.read_csv('data/supermarket_sales.csv')
    
    # Convert Date column to datetime
    df['Date'] = pd.to_datetime(df['Date'], format='%m/%d/%Y')
    df['Month'] = df['Date'].dt.month_name()
    df['Day'] = df['Date'].dt.day_name()
    df['Hour'] = pd.to_datetime(df['Time'], format='%H:%M').dt.hour
    
    return df

# Load the data
try:
    df = load_data()
except Exception as e:
    st.error(f"Error loading data: {e}")
    st.stop()

# Header
st.markdown('<p class="main-header">🛒 Supermarket Sales Dashboard</p>', unsafe_allow_html=True)
st.markdown("---")

# Sidebar filters
st.sidebar.header("📊 Filters")

# Branch filter
branches = ['All'] + sorted(df['Branch'].unique().tolist())
selected_branch = st.sidebar.selectbox("Select Branch", branches)

# City filter
cities = ['All'] + sorted(df['City'].unique().tolist())
selected_city = st.sidebar.selectbox("Select City", cities)

# Customer type filter
customer_types = ['All'] + sorted(df['Customer type'].unique().tolist())
selected_customer_type = st.sidebar.selectbox("Select Customer Type", customer_types)

# Product line filter
product_lines = ['All'] + sorted(df['Product line'].unique().tolist())
selected_product_line = st.sidebar.selectbox("Select Product Line", product_lines)

# Date range filter
date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(df['Date'].min(), df['Date'].max()),
    min_value=df['Date'].min(),
    max_value=df['Date'].max()
)

st.sidebar.markdown("---")
st.sidebar.info("💡 Use filters to explore different segments of the data")

# Apply filters
filtered_df = df.copy()

if selected_branch != 'All':
    filtered_df = filtered_df[filtered_df['Branch'] == selected_branch]

if selected_city != 'All':
    filtered_df = filtered_df[filtered_df['City'] == selected_city]

if selected_customer_type != 'All':
    filtered_df = filtered_df[filtered_df['Customer type'] == selected_customer_type]

if selected_product_line != 'All':
    filtered_df = filtered_df[filtered_df['Product line'] == selected_product_line]

if len(date_range) == 2:
    filtered_df = filtered_df[
        (filtered_df['Date'] >= pd.Timestamp(date_range[0])) & 
        (filtered_df['Date'] <= pd.Timestamp(date_range[1]))
    ]

# Key Metrics
st.header("📈 Key Performance Indicators")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    total_sales = filtered_df['Total'].sum()
    st.metric("💰 Total Sales", f"₹{total_sales:,.2f}")

with col2:
    total_transactions = len(filtered_df)
    st.metric("🧾 Total Transactions", f"{total_transactions:,}")

with col3:
    avg_transaction = filtered_df['Total'].mean()
    st.metric("📊 Avg Transaction", f"₹{avg_transaction:,.2f}")

with col4:
    total_quantity = filtered_df['Quantity'].sum()
    st.metric("📦 Total Items Sold", f"{total_quantity:,}")

with col5:
    avg_rating = filtered_df['Rating'].mean()
    st.metric("⭐ Avg Rating", f"{avg_rating:.2f}/10")

st.markdown("---")

# Two column layout for charts
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("🏪 Sales by Branch")
    branch_sales = filtered_df.groupby('Branch')['Total'].sum().reset_index()
    fig_branch = px.bar(
        branch_sales, 
        x='Branch', 
        y='Total',
        color='Total',
        color_continuous_scale='Blues',
        labels={'Total': 'Total Sales (₹)', 'Branch': 'Branch'},
        text='Total'
    )
    fig_branch.update_traces(texttemplate='₹%{text:.2s}', textposition='outside')
    fig_branch.update_layout(showlegend=False, height=400)
    st.plotly_chart(fig_branch, use_container_width=True)

with col_right:
    st.subheader("🛍️ Sales by Product Line")
    product_sales = filtered_df.groupby('Product line')['Total'].sum().reset_index()
    product_sales = product_sales.sort_values('Total', ascending=True)
    fig_product = px.bar(
        product_sales, 
        x='Total', 
        y='Product line',
        orientation='h',
        color='Total',
        color_continuous_scale='Greens',
        labels={'Total': 'Total Sales (₹)', 'Product line': 'Product Line'},
        text='Total'
    )
    fig_product.update_traces(texttemplate='₹%{text:.2s}', textposition='outside')
    fig_product.update_layout(showlegend=False, height=400)
    st.plotly_chart(fig_product, use_container_width=True)

# Second row of charts
col_left2, col_right2 = st.columns(2)

with col_left2:
    st.subheader("👥 Customer Type Distribution")
    customer_dist = filtered_df.groupby('Customer type')['Total'].sum().reset_index()
    fig_customer = px.pie(
        customer_dist, 
        values='Total', 
        names='Customer type',
        color_discrete_sequence=px.colors.sequential.RdBu,
        hole=0.4
    )
    fig_customer.update_traces(textposition='inside', textinfo='percent+label')
    fig_customer.update_layout(height=400)
    st.plotly_chart(fig_customer, use_container_width=True)

with col_right2:
    st.subheader("💳 Payment Method Distribution")
    payment_dist = filtered_df.groupby('Payment')['Total'].sum().reset_index()
    fig_payment = px.pie(
        payment_dist, 
        values='Total', 
        names='Payment',
        color_discrete_sequence=px.colors.sequential.Purples_r,
        hole=0.4
    )
    fig_payment.update_traces(textposition='inside', textinfo='percent+label')
    fig_payment.update_layout(height=400)
    st.plotly_chart(fig_payment, use_container_width=True)

# Time-based analysis
st.subheader("📅 Sales Trends Over Time")
daily_sales = filtered_df.groupby('Date')['Total'].sum().reset_index()
fig_timeline = px.line(
    daily_sales, 
    x='Date', 
    y='Total',
    labels={'Total': 'Total Sales (₹)', 'Date': 'Date'},
    markers=True
)
fig_timeline.update_traces(line_color='#1f77b4', line_width=2)
fig_timeline.update_layout(height=400, hovermode='x unified')
st.plotly_chart(fig_timeline, use_container_width=True)

# Third row - hour and day analysis
col_left3, col_right3 = st.columns(2)

with col_left3:
    st.subheader("🕐 Sales by Hour")
    hourly_sales = filtered_df.groupby('Hour')['Total'].sum().reset_index()
    fig_hour = px.bar(
        hourly_sales, 
        x='Hour', 
        y='Total',
        color='Total',
        color_continuous_scale='Viridis',
        labels={'Total': 'Total Sales (₹)', 'Hour': 'Hour of Day'}
    )
    fig_hour.update_layout(showlegend=False, height=400)
    st.plotly_chart(fig_hour, use_container_width=True)

with col_right3:
    st.subheader("📆 Sales by Day of Week")
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    day_sales = filtered_df.groupby('Day')['Total'].sum().reset_index()
    day_sales['Day'] = pd.Categorical(day_sales['Day'], categories=day_order, ordered=True)
    day_sales = day_sales.sort_values('Day')
    fig_day = px.bar(
        day_sales, 
        x='Day', 
        y='Total',
        color='Total',
        color_continuous_scale='Oranges',
        labels={'Total': 'Total Sales (₹)', 'Day': 'Day of Week'}
    )
    fig_day.update_layout(showlegend=False, height=400)
    st.plotly_chart(fig_day, use_container_width=True)

# Gender analysis
st.subheader("👫 Gender-based Analysis")
col_g1, col_g2 = st.columns(2)

with col_g1:
    gender_sales = filtered_df.groupby('Gender')['Total'].sum().reset_index()
    fig_gender = px.bar(
        gender_sales, 
        x='Gender', 
        y='Total',
        color='Gender',
        color_discrete_map={'Male': '#636EFA', 'Female': '#EF553B'},
        labels={'Total': 'Total Sales (₹)', 'Gender': 'Gender'},
        text='Total'
    )
    fig_gender.update_traces(texttemplate='₹%{text:.2s}', textposition='outside')
    fig_gender.update_layout(height=400)
    st.plotly_chart(fig_gender, use_container_width=True)

with col_g2:
    gender_product = filtered_df.groupby(['Gender', 'Product line'])['Total'].sum().reset_index()
    fig_gender_product = px.bar(
        gender_product, 
        x='Product line', 
        y='Total',
        color='Gender',
        barmode='group',
        color_discrete_map={'Male': '#636EFA', 'Female': '#EF553B'},
        labels={'Total': 'Total Sales (₹)', 'Product line': 'Product Line'}
    )
    fig_gender_product.update_layout(height=400)
    st.plotly_chart(fig_gender_product, use_container_width=True)

# Rating analysis
st.subheader("⭐ Rating Analysis")
col_r1, col_r2 = st.columns(2)

with col_r1:
    avg_rating_by_product = filtered_df.groupby('Product line')['Rating'].mean().reset_index()
    avg_rating_by_product = avg_rating_by_product.sort_values('Rating', ascending=True)
    fig_rating = px.bar(
        avg_rating_by_product, 
        x='Rating', 
        y='Product line',
        orientation='h',
        color='Rating',
        color_continuous_scale='RdYlGn',
        labels={'Rating': 'Average Rating', 'Product line': 'Product Line'},
        text='Rating'
    )
    fig_rating.update_traces(texttemplate='%{text:.2f}', textposition='outside')
    fig_rating.update_layout(showlegend=False, height=400)
    st.plotly_chart(fig_rating, use_container_width=True)

with col_r2:
    rating_dist = filtered_df['Rating'].value_counts().sort_index().reset_index()
    rating_dist.columns = ['Rating', 'Count']
    fig_rating_dist = px.histogram(
        filtered_df, 
        x='Rating',
        nbins=20,
        color_discrete_sequence=['#17becf'],
        labels={'Rating': 'Rating', 'count': 'Frequency'}
    )
    fig_rating_dist.update_layout(height=400, showlegend=False)
    st.plotly_chart(fig_rating_dist, use_container_width=True)

# Data table
st.markdown("---")
st.subheader("📋 Detailed Data View")

# Add a checkbox to show/hide the data table
show_data = st.checkbox("Show detailed data table", value=False)

if show_data:
    # Display options
    col_d1, col_d2 = st.columns(2)
    with col_d1:
        rows_to_display = st.slider("Number of rows to display", 10, 100, 20)
    with col_d2:
        sort_column = st.selectbox("Sort by", filtered_df.columns.tolist())
    
    # Display the table
    st.dataframe(
        filtered_df.sort_values(sort_column, ascending=False).head(rows_to_display),
        use_container_width=True,
        height=400
    )
    
    # Download button
    csv = filtered_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download filtered data as CSV",
        data=csv,
        file_name=f"filtered_supermarket_sales_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
        mime='text/csv',
    )

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #666; padding: 2rem 0;'>
        <p>🛒 Supermarket Sales Dashboard | Built with Streamlit & Plotly</p>
    </div>
    """, 
    unsafe_allow_html=True
)
