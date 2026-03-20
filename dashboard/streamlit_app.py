import sys
import os
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Fix path so Streamlit can access src folder
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.tools.data_loader import load_dataset
from src.orchestrator.workflow import run_autonomous_data_scientist
from src.agents.query_agent import answer_question

st.set_page_config(page_title="Autonomous AI Data Scientist", layout="wide")

st.title("Autonomous AI Data Scientist with Decision Intelligence")

st.write("""
This AI system automatically analyzes business datasets,
trains ML models, generates insights, and recommends decisions.
""")

# -----------------------------
# Load dataset
# -----------------------------

df = load_dataset()

st.subheader("Dataset Preview")
st.dataframe(df.head())

# -----------------------------
# Sales by Region Chart
# -----------------------------

st.subheader("Sales by Region")

sales_region = df.groupby("Region")["Sales"].sum()

fig1, ax1 = plt.subplots()
sales_region.plot(kind="bar", ax=ax1)
ax1.set_ylabel("Sales")

st.pyplot(fig1)

# -----------------------------
# Profit by Category Chart
# -----------------------------

st.subheader("Profit by Category")

profit_category = df.groupby("Category")["Profit"].sum()

fig2, ax2 = plt.subplots()
profit_category.plot(kind="bar", ax=ax2)
ax2.set_ylabel("Profit")

st.pyplot(fig2)

# -----------------------------
# Discount vs Profit Chart
# -----------------------------

st.subheader("Discount vs Profit")

fig3, ax3 = plt.subplots()
ax3.scatter(df["Discount"], df["Profit"])
ax3.set_xlabel("Discount")
ax3.set_ylabel("Profit")

st.pyplot(fig3)

# -----------------------------
# Run Autonomous AI Agents
# -----------------------------

st.subheader("Run Autonomous AI Analysis")

if st.button("Run AI Agents"):

    st.write("Running AI agents pipeline...")

    run_autonomous_data_scientist()

    st.success("Analysis Completed")

# -----------------------------
# Ask AI Questions
# -----------------------------

st.subheader("Ask Questions About the Dataset")

question = st.text_input("Enter your question")

if st.button("Ask AI"):

    response = answer_question(question)

    st.write(response)