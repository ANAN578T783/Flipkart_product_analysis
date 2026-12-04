# Power BI dashboard steps
1. Get Data > Text/CSV > other_products_cleaned.csv (or Get Data > MySQL database: localhost, flipkart_db).
2. New measures:
   - Total Products = COUNTROWS(other_products_cleaned)
   - Avg Rating = AVERAGE(other_products_cleaned[rating])
   - Avg Discount % = AVERAGE(other_products_cleaned[discount_percentage])
   - Avg Retail Price = AVERAGE(other_products_cleaned[retail_price])
   (If loaded from MySQL, use the table name shown in Power BI.)
3. KPI cards: the four measures.
4. Bar charts: product count by category, brand, seller; Avg Discount % by category.
5. Clustered column: average retail_price and discount_price by category.
6. Donuts: stock_status, rating_category.
7. Scatter: rating vs num_reviews (put product_id in Values).
8. Tables: top rated, highest discount, seller performance.
9. Slicers: category, sub_category, brand, seller_name, rating, retail_price, stock_status.
10. Save as flipkart_dashboard.pbix.
