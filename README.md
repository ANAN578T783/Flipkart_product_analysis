# Flipkart Product Analytics & Business Intelligence Dashboard

## Overview
Pandas cleaning, EDA, MySQL storage, SQL analysis, Streamlit app and Power BI dashboard.

## Setup
1. Install MySQL Server, then: pip install -r requirements.txt
2. Keep the three dataset files (flipkart_other_products.csv, flipkart_category_catalog.json, flipkart_seller_performance.json) in this folder.
3. Set the database password. PowerShell: `$env:MYSQL_PASSWORD="..."`  Mac/Linux: `export MYSQL_PASSWORD=...`
4. From that terminal run `jupyter notebook`, then run flipkart_analysis.ipynb. It recreates the tables and loads data.
5. Run: streamlit run app.py

## Database
flipkart_db: flipkart_other_products, category_catalog, seller_performance, view seller_summary.

## Reports
Business_Insights_Report.md, powerbi_guide.md

## GitHub repository
Add your repository link here.
