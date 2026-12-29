# Campus Cafeteria Sales & Trend Dashboard

Interactive dashboard for cafeteria sales, built with Python, pandas, Plotly and Streamlit.

**Live demo:** https://cafeteria-dashboard-ugs9kdryllssjhn7jecfbo.streamlit.app

## Features
- Data cleaning: duplicates, missing values, inconsistent item names
- Total revenue, items sold and transactions
- Daily, item-wise and hourly sales charts
- Date and item filters, CSV download

## Run locally
pip install -r requirements.txt
python generate_data.py
python clean_data.py
streamlit run app.py

Note: the data is synthetic.
