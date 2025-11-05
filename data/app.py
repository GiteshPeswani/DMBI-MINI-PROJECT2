# app.py - Streamlit Mental Health Dashboard (Interactive)

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# Load predictions
# -------------------------------
df_pred = pd.read_csv("../data/new_survey_predictions.csv")

st.title("Mental Health Stress Analysis Dashboard")
st.markdown("Visualizations and insights from predicted stress survey data.")

# -------------------------------
# Sidebar Filters
# -------------------------------
st.sidebar.header("Filters")
age_min, age_max = int(df_pred['Age'].min()), int(df_pred['Age'].max())
selected_age = st.sidebar.slider("Select Age Range", age_min, age_max, (age_min, age_max))

countries = df_pred['Country'].unique().tolist()
selected_countries = st.sidebar.multiselect("Select Countries", countries, default=countries)

# Filter dataframe
df_filtered = df_pred[
    (df_pred['Age'] >= selected_age[0]) & 
    (df_pred['Age'] <= selected_age[1]) &
    (df_pred['Country'].isin(selected_countries))
]

# -------------------------------
# 1️⃣ Average predicted probability
# -------------------------------
avg_prob = df_filtered['stressed_prob'].mean()
st.subheader(f"Average predicted probability of being stressed: {avg_prob:.4f}")

# -------------------------------
# 2️⃣ Country-wise percentage of predicted stressed
# -------------------------------
country_stress = df_filtered.groupby('Country')['stressed_pred'].mean().sort_values(ascending=False)
st.subheader("Top 10 Countries by Predicted Stress Probability")
st.dataframe(country_stress.head(10))

# -------------------------------
# 3️⃣ Graphs
# -------------------------------
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10,5)

# Graph 1: Age Distribution by Predicted Stress
fig1, ax1 = plt.subplots()
sns.histplot(
    data=df_filtered,
    x='Age',
    hue='stressed_pred',
    multiple='stack',
    palette={0:'green', 1:'red'},
    ax=ax1
)
ax1.set_title("Age Distribution by Predicted Stress")
ax1.set_xlabel("Age")
ax1.set_ylabel("Count")
ax1.legend(title='Stress', labels=['Not Stressed','Stressed'])
st.pyplot(fig1)

# Graph 2: Top 10 Countries by Predicted Stress Probability
top10_countries = country_stress.head(10)
fig2, ax2 = plt.subplots()
sns.barplot(
    x=top10_countries.values,
    y=top10_countries.index,
    palette="Reds_r",
    ax=ax2
)
ax2.set_title("Top 10 Countries by Predicted Stress Probability")
ax2.set_xlabel("Predicted Stress Probability")
ax2.set_ylabel("Country")
st.pyplot(fig2)

# Graph 3: Predicted Stress Count
# Graph 3: Predicted Stress Count (Fixed)
fig3, ax3 = plt.subplots()

# Convert stressed_pred to string
df_filtered['stressed_pred_str'] = df_filtered['stressed_pred'].astype(str)

sns.countplot(
    data=df_filtered,
    x='stressed_pred_str',
    palette={'0':'green', '1':'red'},
    ax=ax3
)
ax3.set_title("Predicted Stress Count")
ax3.set_xlabel("Stress")
ax3.set_ylabel("Count")
ax3.set_xticks([0,1])
ax3.set_xticklabels(['Not Stressed','Stressed'])
st.pyplot(fig3)

# -------------------------------
# 4️⃣ Insights
# -------------------------------
st.subheader("Insights")
if not df_filtered.empty:
    most_stressed_age_group = df_filtered[df_filtered['stressed_pred']==1]['Age'].mode()[0]
    most_stressed_country = top10_countries.index[0]

    st.write(f"1. Average predicted stress probability across filtered respondents: {avg_prob:.2f}")
    st.write(f"2. Most stressed age group: {most_stressed_age_group}")
    st.write(f"3. Country with highest predicted stress: {most_stressed_country}")
else:
    st.write("No data available for selected filters.")
