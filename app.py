import streamlit as st
import pandas as pd
import plotly.express as px
from groq import Groq

st.set_page_config(page_title="AI Data Dashboard", page_icon="📊", layout="wide")
st.title("📊 AI-Powered Data Dashboard")
st.write("Upload any CSV dataset to visualize trends and ask questions using AI.")

# Connect Groq API securely via Streamlit Secrets
api_key = st.secrets["GROQ_API_KEY"]

uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    # 1. Data Overview KPIs
    st.subheader("1. Dataset Overview")
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Rows", df.shape[0])
    col2.metric("Total Columns", df.shape[1])
    col3.metric("Missing Values", int(df.isnull().sum().sum()))

    st.dataframe(df.head(10), use_container_width=True)

    # 2. Interactive Visualization
    st.subheader("2. Quick Visualization")
    numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()
    all_cols = df.columns.tolist()

    if numeric_cols:
        c1, c2 = st.columns(2)
        x_axis = c1.selectbox("Select X-Axis (Category/Date)", all_cols)
        y_axis = c2.selectbox("Select Y-Axis (Numeric Value)", numeric_cols)

        fig = px.bar(df.head(30), x=x_axis, y=y_axis, title=f"{y_axis} by {x_axis}")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No numeric columns found for charting.")

    # 3. Ask AI About Your Data
    st.subheader("3. Ask AI Insights")
    question = st.text_input("Ask a question about this dataset (e.g., What are the key trends?):")

    if question:
        with st.spinner("Analyzing data..."):
            try:
                client = Groq(api_key=api_key)
                data_summary = f"Columns: {list(df.columns)}\nSummary Stats:\n{df.describe().to_string()}\nSample Rows:\n{df.head(15).to_string()}"

                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[
                        {"role": "system", "content": "You are a professional data analyst. Answer clearly in English using the dataset summary provided."},
                        {"role": "user", "content": f"Dataset Info:\n{data_summary}\n\nQuestion: {question}"}
                    ]
                )
                st.success("### AI Analysis:")
                st.write(response.choices[0].message.content)
            except Exception as e:
                st.error(f"An error occurred: {e}")
