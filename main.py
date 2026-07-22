import streamlit as st
from utils.styles import load_css
import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

from utils.charts import (
    finish_chart,
    add_bar_labels,
    PRIMARY_BLUE
)


load_css()

st.set_page_config(
    page_title="Real Estate Intelligence",
    #page_icon="assets/icon.png", 
    layout="wide",
    initial_sidebar_state="collapsed")

st.title("Machine Learning-Based Real Estate Buyer Segmentation")

DATA_PATH = Path("generated csv")
df = pd.read_csv("clients.csv")
df1 = pd.read_csv("properties.csv")
df_ml = pd.read_csv(DATA_PATH / "clusterd_data.csv")
df_ml_gp = pd.read_csv(DATA_PATH / "clusterd_data_grouped.csv")

df_ml['country'] = df['country']
df_ml['region'] = df['region']
df_ml['referral_channel'] = df['referral_channel']
df_ml['satisfaction_score_og'] = df['satisfaction_score']

with st.expander("Machine Learning Workflow & Methodology"):
    st.markdown("""
## Machine Learning Workflow

This project applies **unsupervised machine learning** to identify meaningful customer segments within a real estate customer base. The complete workflow consisted of the following stages.

---

### 1. Data Integration

The original dataset consisted of two separate tables:

- **Clients Table** – Customer demographic and behavioral information.
- **Properties Table** – Property ownership and investment details.

The **Properties** table was first aggregated at the customer level using **GroupBy**, generating customer-level features such as:

- Property Count
- Total Property Value
- Total Floor Area
- Average Property Value
- Average Floor Area

The aggregated property information was then **left joined** with the Clients table to create a single customer-level dataset.

---

### 2. Feature Engineering

Several additional features were prepared before clustering.

- Date of Birth was converted into **Age**
- Property-level information was aggregated into customer-level statistics
- Categorical variables were converted into numerical representations using encoding techniques suitable for clustering
- Numerical variables were standardized using feature scaling to ensure equal contribution during distance calculations.

---

### 3. Feature Selection

The following variables were excluded from the clustering model:

- `client_id`
- `client_ref`
- `gender`
- `referral_channel`
- `region`
- `avg_property_value`
- `avg_floor_area`
- `country`

#### Why was Country removed?

Approximately **80% of customers belonged to the USA**, while the remaining customers were distributed across **nine different countries**.

Including **Country** caused K-Means to primarily separate customers based on geography rather than purchasing behaviour. This resulted in several country-specific clusters with very small sample sizes.

To obtain meaningful business segments, **Country was intentionally excluded** from the final clustering model.

The final clustering model therefore focused on behavioural variables such as:

- Age
- Property Count
- Total Property Value
- Total Floor Area
- Customer Type
- Acquisition Purpose
- Loan Status
- Satisfaction Score

---

### 4. Clustering

Two clustering algorithms were evaluated:

- **K-Means Clustering**
- **Hierarchical Clustering**

The optimal number of clusters for K-Means was selected using the **Elbow Method**, after which the final model was trained using **6 clusters**.

---

### 5. Cluster Interpretation

Each cluster was analysed using customer characteristics including:

- Average age
- Property ownership
- Total property value
- Floor area
- Customer type
- Acquisition purpose
- Loan adoption
- Satisfaction level

Based on these characteristics, business-friendly names were assigned to each cluster to improve interpretability.

---

### 6. Business Dashboard

The final Streamlit dashboard allows users to:

- Explore each customer segment individually
- Compare segment size and property value contribution
- Analyse loan adoption behaviour
- Study acquisition channels
- Evaluate customer satisfaction
- Explore purchase purpose
- Filter by country and region (with appropriate statistical warnings for small sample sizes)

---

The objective of this workflow is not only to identify customer clusters, but also to transform them into **interpretable business segments** that support marketing, sales, and customer strategy decisions.
""")

container = st.container(border=True)

with container:
    st.subheader('Select Customer Segment')
    page = st.segmented_control(
        "page",
        [
            "Premium Home Buyers",
            "Individual Investment Buyers",
            "Independent Home Buyers (No Loan)",
            "Corporate Buyers",
            "High-Net-Worth Buyers",
            "Loan-Assisted Home Buyers",
            "All"
        ],
        default="All",
        width="stretch",
        label_visibility="collapsed"
    )

if page is None:
    st.info("👆 Please select a customer segment to continue.")
    st.stop()


cluster_map = {
    "High-Net-Worth Buyers": 0,
    "Corporate Buyers": 1,
    "Premium Home Buyers": 2,
    "Individual Investment Buyers": 3,
    "Independent Home Buyers (No Loan)": 4,
    "Loan-Assisted Home Buyers": 5,
    "All" : 6
}

segment_summary = {
    "High-Net-Worth Buyers": """
- Own the largest property portfolios with the highest average property value and floor area.
- Primarily individual buyers with a small proportion of corporate customers.
- Represent the company's premium customer segment.
- Contribute significantly to the overall property value.
""",

    "Corporate Buyers": """
- Predominantly corporate customers purchasing high-value properties.
- Moderate mix of residential and investment acquisitions.
- Important segment for high-value transactions.
- Represents commercial and business-focused buyers.
""",

    "Premium Home Buyers": """
- Financially established individual home buyers.
- Purchase relatively high-value residential properties.
- Own larger homes than the average customer.
- Primarily buy properties for personal residential use.
""",

    "Individual Investment Buyers": """
- Individual customers purchasing properties mainly for investment.
- Typically own multiple properties.
- Focus on portfolio growth rather than owner occupancy.
- Good target for investment-related services.
""",

    "Independent Home Buyers (No Loan)": """
- Individual customers purchasing homes without financing.
- Entire segment consists of residential buyers.
- Demonstrates strong financial independence.
- Lower dependence on mortgage products.
""",

    "Loan-Assisted Home Buyers": """
- Individual customers purchasing homes using financing.
- Residential home buyers with moderate property values.
- High dependence on mortgage products.
- Important segment for loan and financing services.
""",

    "All": """
This section summarizes the overall customer portfolio across all identified buyer segments.
"""
}
st.subheader("Segment Summary")
st.info(segment_summary[page])

cluster = cluster_map[page]

cluster_country_region = (
    df_ml.groupby(['cluster', 'country', 'region'])
         .size()
         .reset_index(name='customer_count')
)

def cnt_clst_sel(country, cluster):
    t = cluster_country_region.copy()

    if country != "All":
        t = t[t["country"] == country]

    if cluster!= 6:
        t = t[t["cluster"] == cluster]

    return t

def df_clst_sel(country, cluster):
    t = df_ml.copy()

    if country != "All":
        t = t[t["country"] == country]

    if cluster != 6:
        t = t[t["cluster"] == cluster]

    return t

df_cluster = df_clst_sel("All", cluster)

df_main=df_cluster

show_country = st.toggle("Show Country level filter")

if show_country:

    st.warning(
            """
            **Interpret results with caution.**

            Many countries contain only a small number of customers. Due to the limited sample size, regional statistics may not be reliable and should not be used to draw strong business conclusions.
            """,
            icon="⚠️"
        )

    container = st.container(border=True)
    with container:
        st.subheader('Select County')
        page1 = st.segmented_control(
            "page1",df_cluster['country'].unique().tolist()+['All'],
            default="All",
            width="stretch",
            label_visibility="collapsed"
        )

    country = page1

    df_cluster_country = df_clst_sel(country, cluster)
    df_main = df_cluster_country


    show_region = st.toggle("Show Region")

    if show_region:

        st.warning(
            """
            **Interpret results with caution.**

            Many regions contain only a small number of customers. Due to the limited sample size, regional statistics may not be reliable and should not be used to draw strong business conclusions.
            """,
            icon="⚠️"
        )

        container = st.container(border=True)

        with container:
            st.subheader('select region')
            page2 = st.segmented_control(
                "page2",
                df_cluster_country['region'].unique().tolist() + ['All'],
                default="All",
                width="stretch",
                label_visibility="collapsed"
            )

        region = page2
        if region == "All":
            df_cluster_country_region = df_cluster_country
        else:
            df_cluster_country_region = df_cluster_country[
                df_cluster_country['region'] == region
            ]

        df_main = df_cluster_country_region

total_population = df['client_id'].count().item()
total_Amount = df_ml['total_property_value'].sum().item()

container = st.container(border=True)
with container:
    st.subheader("Segment Overview")
    col1, col2 = st.columns(2)
    with col1:
        st.metric(
        label="Customer Share",
        value=f"{(((df_main['age'].count().item())*100)/total_population):.2f}%",
        )
        
        st.metric(
        label="Share of Total Property Value",
        value=f"{(((df_main['total_property_value'].sum().item())*100)/total_Amount):.2f}%",
        )

        st.metric(
        label="Average Properties per Customer",
        value=f"{(df_main['property_count'].mean().item()):.2f}",
        )

        
    with col2:
        st.metric(
        label="Customers in Segment",
        value=f"{(df_main['age'].count().item())}",
        )
        
        st.metric(
        label="Total Property Value",
        value=f"{((df_main['total_property_value'].sum().item())/1000000):.2f}M",
        )

        st.metric(
        label="Total Floor Area",
        value=f"{((df_main['total_floor_area'].sum().item())/1000000):.2f} M sq ft",
        )

        


container = st.container(border=True)
with container:
    st.subheader("Loan & Acquisition")
    col1, col2 = st.columns(2)
    with col1:
        st.metric(
        label="Loan Adoption Rate",
        value=f"{((((df_main['loan_applied']=='Yes').mean().item())*100)):.2f}%",
        )
        
        container = st.container(border=True)
        with container:
            fig, ax = plt.subplots(figsize=(8,5))

            sns.countplot(
                data=df_main,
                x="loan_applied",
                color="#2563EB",
                ax=ax
            )

            # Count labels on top of bars
            for bar in ax.patches:
                ax.text(
                    bar.get_x() + bar.get_width()/2,
                    bar.get_height() + 2,           # Adjust padding if needed
                    f"{int(bar.get_height())}",
                    ha="center",
                    va="bottom",
                    color="white",
                    fontsize=10,
                    fontweight="bold"
                )

            finish_chart(
                fig,
                ax,
                title="Loan Adoption Distribution",
                xlabel="Loan Applied",
                ylabel="Number of Customers"
            )

            st.pyplot(fig)
        
    with col2:
        st.metric(
                label="Primary Acquisition Channel",
                value=f"{(((df_main['referral_channel'].mode().item())))}",
                )
        
        container = st.container(border=True)
        with container:
            fig, ax = plt.subplots(figsize=(8,5))

            sns.countplot(
                data=df_main,
                x="referral_channel",
                color="#2563EB",
                ax=ax
            )

            # Count labels on top of bars
            for bar in ax.patches:
                ax.text(
                    bar.get_x() + bar.get_width()/2,
                    bar.get_height() + 2,           # Adjust padding if needed
                    f"{int(bar.get_height())}",
                    ha="center",
                    va="bottom",
                    color="white",
                    fontsize=10,
                    fontweight="bold"
                )

            finish_chart(
                fig,
                ax,
                title="Acquisition Channel Distribution",
                xlabel="Acqusation method",
                ylabel="Number of Customers"
            )

            st.pyplot(fig)


container = st.container(border=True)
with container:
    st.subheader("Customer Satisfaction & Purchase Behaviour")
    col1, col2 = st.columns(2)
    with col1:
        st.metric(
        label="Average Satisfaction Rating",
        value=f"{(df_main['satisfaction_score_og'].mean().item()):.2f}/5⭐",
        )
        
        container = st.container(border=True)
        with container:
            fig, ax = plt.subplots(figsize=(8,5))

            sns.countplot(
                data=df_main,
                x="satisfaction_score_og",
                color="#2563EB",
                ax=ax
            )

            # Count labels on top of bars
            for bar in ax.patches:
                ax.text(
                    bar.get_x() + bar.get_width()/2,
                    bar.get_height() + 2,           # Adjust padding if needed
                    f"{int(bar.get_height())}",
                    ha="center",
                    va="bottom",
                    color="white",
                    fontsize=10,
                    fontweight="bold"
                )

            finish_chart(
                fig,
                ax,
                title="Satisfaction Distribution",
                xlabel="Ratings",
                ylabel="Number of Customers"
            )

            st.pyplot(fig)
        
    with col2:
        st.metric(
                label="Dominant Purchase Purpose",
                value=f"{(((df_main['acquisition_purpose'].mode().item())))}",
                )
        
        container = st.container(border=True)
        with container:
            fig, ax = plt.subplots(figsize=(8,5))

            sns.countplot(
                data=df_main,
                x="acquisition_purpose",
                color="#2563EB",
                ax=ax
            )

            # Count labels on top of bars
            for bar in ax.patches:
                ax.text(
                    bar.get_x() + bar.get_width()/2,
                    bar.get_height() + 2,           # Adjust padding if needed
                    f"{int(bar.get_height())}",
                    ha="center",
                    va="bottom",
                    color="white",
                    fontsize=10,
                    fontweight="bold"
                )

            finish_chart(
                fig,
                ax,
                title="Purchase Purpose Distribution",
                xlabel="Purchase Purpose",
                ylabel="Number of Customers"
            )

            st.pyplot(fig)