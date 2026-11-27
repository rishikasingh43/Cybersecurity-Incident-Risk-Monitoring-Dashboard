
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Cybersecurity Risk Monitor",
    page_icon="🔐",
    layout="wide"
)

st.title("🔐 Cybersecurity Incident & Risk Monitoring")
st.write("Monitor security incidents and analyze potential risks.")

# Sample demonstration data
data = {
    "Incident ID": ["INC001", "INC002", "INC003", "INC004",
                    "INC005", "INC006", "INC007"],
    "Incident Type": [
        "Failed Login",
        "Suspicious Login",
        "Malware Alert",
        "Unauthorized Access",
        "Failed Login",
        "Data Access",
        "Malware Alert"
    ],
    "Severity": [
        "High", "Medium", "Critical", "High",
        "Low", "Medium", "Critical"
    ],
    "Status": [
        "Open", "Resolved", "Open", "In Progress",
        "Resolved", "Open", "In Progress"
    ]
}

df = pd.DataFrame(data)

# Sidebar filters
st.sidebar.header("Incident Filters")

severity = st.sidebar.multiselect(
    "Select Severity",
    options=df["Severity"].unique(),
    default=df["Severity"].unique()
)

filtered_df = df[df["Severity"].isin(severity)]

# Dashboard metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Incidents", len(filtered_df))
col2.metric(
    "Critical Incidents",
    len(filtered_df[filtered_df["Severity"] == "Critical"])
)
col3.metric(
    "Open Incidents",
    len(filtered_df[filtered_df["Status"] == "Open"])
)

st.divider()

# Incident analysis
st.subheader("Incident Severity Analysis")

severity_counts = filtered_df["Severity"].value_counts()
st.bar_chart(severity_counts)

st.subheader("Incident Records")

st.dataframe(filtered_df, use_container_width=True)

st.subheader("Incident Status Distribution")

status_counts = filtered_df["Status"].value_counts()
st.bar_chart(status_counts)

st.caption(
    "Note: This dashboard currently uses sample demonstration data."
)
