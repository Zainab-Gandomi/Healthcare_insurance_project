import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Dashboard configuration
st.set_page_config(
    page_title="Healthcare Insurance Cost Analysis",
    layout="wide"
)

st.title("Healthcare Insurance Cost Analysis")

st.write(
    "An interactive dashboard exploring the relationships "
    "between personal characteristics, geographical regions "
    "and recorded medical insurance charges."
)

# Load the cleaned dataset
file_path = (
    Path(__file__).resolve().parent
    / "project_data"
    / "insurance_cleaned_data.csv"
)

try:
    df = pd.read_csv(file_path)
except FileNotFoundError:
    st.error("Cleaned dataset not found.")
    st.stop()

# Interactive sidebar filters
st.sidebar.header("Dashboard Filters")

age_range = st.sidebar.slider(
    "Select Age Range",
    min_value=int(df["age"].min()),
    max_value=int(df["age"].max()),
    value=(int(df["age"].min()), int(df["age"].max()))
)

smoking_status = st.sidebar.multiselect(
    "Select Smoking Status",
    options=sorted(df["smoker"].unique()),
    default=sorted(df["smoker"].unique())
)

regions = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["region"].unique()),
    default=sorted(df["region"].unique())
)

# Filter the dataset
filtered_df = df[
    (df["age"].between(age_range[0], age_range[1]))
    & (df["smoker"].isin(smoking_status))
    & (df["region"].isin(regions))
]

# Handle empty selections
if filtered_df.empty:
    st.warning("No records match your selected filters.")
    st.stop()

# Display dynamic statistics
st.subheader("Dataset Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Records",
    f"{len(filtered_df):,}"
)

col2.metric(
    "Mean Charge",
    f"{filtered_df['charges'].mean():,.2f}"
)

col3.metric(
    "Median Charge",
    f"{filtered_df['charges'].median():,.2f}"
)

# Display filtered records
st.subheader("Dataset Preview")
st.dataframe(filtered_df.head(10))


# Distribution of recorded medical charges
st.subheader("Distribution of Insurance Charges")

fig, ax = plt.subplots(figsize=(10, 4))

sns.histplot(
    data=filtered_df,
    x="charges",
    bins=30,
    kde=False,
    color="steelblue",
    ax=ax
)

ax.set_title("Distribution of Recorded Medical Charges")
ax.set_xlabel("Recorded Medical Charges")
ax.set_ylabel("Frequency")

fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

# Compare recorded charges by smoking status
st.subheader("Insurance Charges by Smoking Status")

fig, ax = plt.subplots(figsize=(10, 4))

sns.boxplot(
    data=filtered_df,
    x="smoker",
    y="charges",
    hue="smoker",
    palette={"no": "steelblue", "yes": "coral"},
    legend=False,
    ax=ax
)

ax.set_title("Comparison of Charges by Smoking Status")
ax.set_xlabel("Smoking Status")
ax.set_ylabel("Recorded Medical Charges")

fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

# Display group sizes
smoking_counts = filtered_df.groupby("smoker")["charges"].count()

st.caption(
    "Group sizes: " +
    ", ".join(
        f"{group}: {count:,}"
        for group, count in smoking_counts.items()
    )
)


# Compare recorded medical charges across regions
st.subheader("Insurance Charges by Region")

region_summary = filtered_df.groupby("region")["charges"].agg(
    ["count", "mean", "median"]
).reset_index()

fig, ax = plt.subplots(figsize=(10, 4))

sns.barplot(
    data=region_summary,
    x="region",
    y="mean",
    color="steelblue",
    ax=ax
)

ax.set_title("Mean Recorded Medical Charges by Region")
ax.set_xlabel("Geographical Region")
ax.set_ylabel("Mean Recorded Medical Charges")

# Display values above bars
for container in ax.containers:
    ax.bar_label(container, fmt="%.2f", padding=3)

ax.margins(y=0.15)

fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

# Display regional summary statistics
st.dataframe(
    region_summary.rename(columns={
        "region": "Region",
        "count": "Total Records",
        "mean": "Mean Charge",
        "median": "Median Charge"
    }).round(2),
    hide_index=True
)


# Analyse relationships between age, BMI and charges
st.subheader("Relationships Between Personal Attributes and Charges")

col1, col2 = st.columns(2)

# Age and charges scatter plot
with col1:
    fig, ax = plt.subplots(figsize=(7, 5))

    sns.scatterplot(
        data=filtered_df,
        x="age",
        y="charges",
        hue="smoker",
        palette={"no": "steelblue", "yes": "coral"},
        alpha=0.7,
        ax=ax
    )

    ax.set_title("Age vs Recorded Medical Charges")
    ax.set_xlabel("Age (years)")
    ax.set_ylabel("Recorded Medical Charges")
    ax.legend(title="Smoking Status")

    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

# BMI and charges scatter plot
with col2:
    fig, ax = plt.subplots(figsize=(7, 5))

    sns.scatterplot(
        data=filtered_df,
        x="bmi",
        y="charges",
        hue="smoker",
        palette={"no": "steelblue", "yes": "coral"},
        alpha=0.7,
        ax=ax
    )

    ax.set_title("BMI vs Recorded Medical Charges")
    ax.set_xlabel("Body Mass Index (BMI)")
    ax.set_ylabel("Recorded Medical Charges")
    ax.legend(title="Smoking Status")

    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


# Management narrative based on the full cleaned dataset
st.divider()

st.subheader("Management Findings")

st.caption(
    "The following findings relate to the full cleaned dataset, "
    "rather than the current filter selections."
)

st.markdown("""
**Key Findings**

- Smokers generally have substantially higher recorded medical
  charges than non-smokers.

- Recorded charges tend to increase with age, while the
  relationship between BMI and charges appears more pronounced
  among smokers.

- The Southeast region has the highest mean charge, whereas
  the Northeast has the highest median charge.

**Business Recommendations**

- Use both mean and median charges when supporting
  financial planning.

- Investigate expenditure patterns within demographic
  and smoking groups.

- Collect additional clinical and historical claims data
  before making individual risk or resource allocation decisions.
""")

st.subheader("Analysis Limitations")

st.markdown("""
- The dataset does not contain detailed medical histories,
  diagnoses or dated claims.

- Differences in group sizes should be considered when
  interpreting comparisons.

- Other factors may contribute to the observed relationships.

- The findings demonstrate associations rather than causation.

- Recorded medical charges should not automatically be
  interpreted as insurance premiums.
""")

st.caption(
    "AI-assisted management narrative developed using ChatGPT."
)
