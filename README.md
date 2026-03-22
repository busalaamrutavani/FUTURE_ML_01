# 🚀 Sales Forecasting System

A data-driven sales forecasting dashboard built with Streamlit, utilizing historical Superstore data to predict future demand using a **Trend + Seasonality** model.

## 🌟 Features
- **Interactive Dashboard:** Dynamic visualizations using Plotly and Streamlit.
- **Trend Analysis:** Long-term growth trajectory calculated via Linear Regression.
- **Monthly Seasonality:** Automated detection of peak sales months to aid in inventory planning.
- **Portable Environment:** Includes a self-contained Python 3.12 environment—no system installation required!

## 📂 Project Structure
- `dashboard.py`: Main Streamlit application and forecasting logic.
- `superstore.csv`: Historical transaction dataset (~10,000 rows).
- `business_report.md`: Stakeholder-friendly insights into the audit results.
- `python_portable/`: Self-contained Python environment with all dependencies pre-installed.
- `requirements.txt`: List of Python library dependencies.

## 🚀 How to Run

### 1. Open Terminal
Navigate to the project root:
```powershell
cd "c:\Users\user\OneDrive\Desktop\Amruta"
```

### 2. Launch the Dashboard
Run the dashboard using the included portable Python environment:
```powershell
.\python_portable\python.exe -m streamlit run dashboard.py
```

### 3. View in Browser
Once running, the terminal will provide a URL (typically `http://localhost:8501`). Copy this into your browser.

## 🧠 Model Technical Details
The system uses a combined **Trend + Seasonality** approach:
1. **Trend:** Calculated using `numpy.polyfit` to determine the baseline momentum of the business.
2. **Seasonality:** Calculated by averaging monthly deviations from the trend line over multiple years.
3. **Combination:** The final forecast multiplies the projected trend by the seasonal index to produce realistic, non-linear predictions.

## 🛠️ Business Applications
- **Inventory Management:** Stock up ahead of forecasted seasonal peaks.
- **Staffing:** Increase service capacity during high-demand months.
- **Financial Planning:** Use growth projections for annual budgeting.
