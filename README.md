# 📊 AI-Powered Data Dashboard

An interactive web application built with **Python** and **Streamlit** that automates exploratory data analysis (EDA) for CSV datasets, generates dynamic visualizations, and provides natural-language AI insights powered by **Groq API**.

🔗 **Live Demo:** [Paste your Streamlit App Link here]

---

## ✨ Key Features
- **Instant Dataset Overview:** Automatically calculates total rows, columns, and missing values upon uploading a CSV file.
- **Interactive Visualizations:** Generates dynamic bar charts using **Plotly** where users can choose custom X and Y axes.
- **Ask AI Insights:** Enables users to ask questions about their dataset in plain English and receive automated statistical summaries and trend analysis.
- **Secure & Zero-Setup:** Uses Streamlit Secrets to securely manage API keys so visitors can test the app directly without any configuration.

---

## 🛠️ Tech Stack
- **Language:** Python
- **Frontend / Web Framework:** Streamlit
- **Data Manipulation:** Pandas
- **Visualization:** Plotly Express
- **LLM Integration:** Groq API

---

## 🚀 Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd ai-data-dashboard
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your Groq API Key:**
   Create a `.streamlit/secrets.toml` file in the root directory and add:
   ```toml
   GROQ_API_KEY = "your_groq_api_key_here"
   ```

4. **Run the app:**
   ```bash
   streamlit run app.py
   ```
