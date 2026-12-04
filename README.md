# Flipkart_product_analysis

This project is an end-to-end analytics pipeline on the Flipkart product dataset.
The raw CSV and JSON files are cleaned and explored using Python, Pandas and Seaborn,
then stored in a MySQL-compatible database (MariaDB via XAMPP).
15 SQL queries analyse products, pricing, discounts, ratings and sellers.
A Streamlit app provides a dashboard, filters, data download, CRUD operations
and a SQL query explorer.

Key findings (flipkart_other_products table, 33,334 listings):
- Electronics has the most listings.
- The average rating is about 3.99.
- Average discounts are similar across categories.
- Rating and number of reviews show almost no relationship.
