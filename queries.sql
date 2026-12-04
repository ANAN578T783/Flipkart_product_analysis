-- Q1: Total listings and average rating
SELECT COUNT(*) AS total_listings, ROUND(AVG(rating),2) AS avg_rating FROM flipkart_other_products;
-- Q2: Retail price min, max, average
SELECT MIN(retail_price) AS min_price, MAX(retail_price) AS max_price, ROUND(AVG(retail_price),2) AS avg_price FROM flipkart_other_products;
-- Q3: Calculated discount percentage min, max, average
SELECT ROUND(MIN((retail_price-discount_price)*100/NULLIF(retail_price,0)),2) AS min_disc, ROUND(MAX((retail_price-discount_price)*100/NULLIF(retail_price,0)),2) AS max_disc, ROUND(AVG((retail_price-discount_price)*100/NULLIF(retail_price,0)),2) AS avg_disc FROM flipkart_other_products;
-- Q4: Products with discount above 30 percent
SELECT product_name, retail_price, discount_price, ROUND((retail_price-discount_price)*100/NULLIF(retail_price,0),2) AS calc_disc FROM flipkart_other_products WHERE (retail_price-discount_price)*100/NULLIF(retail_price,0) > 30;
-- Q5: Products rated 4.0 or higher
SELECT product_name, brand, rating FROM flipkart_other_products WHERE rating >= 4.0 ORDER BY rating DESC;
-- Q6: Listings per category and subcategory
SELECT category, sub_category, COUNT(*) AS listings FROM flipkart_other_products GROUP BY category, sub_category ORDER BY listings DESC;
-- Q7: Average calculated discount per category
SELECT category, ROUND(AVG((retail_price-discount_price)*100/NULLIF(retail_price,0)),2) AS avg_disc FROM flipkart_other_products GROUP BY category ORDER BY avg_disc DESC;
-- Q8: Categories with more than 100 listings
SELECT category, COUNT(*) AS listings FROM flipkart_other_products GROUP BY category HAVING COUNT(*) > 100;
-- Q9: Brands with more than 10 listings
SELECT brand, COUNT(*) AS listings FROM flipkart_other_products GROUP BY brand HAVING COUNT(*) > 10 ORDER BY listings DESC;
-- Q10: Top 10 products by calculated discount
SELECT product_name, ROUND((retail_price-discount_price)*100/NULLIF(retail_price,0),2) AS calc_disc FROM flipkart_other_products ORDER BY calc_disc DESC LIMIT 10;
-- Q11: Seller comparison by rating and reviews
SELECT seller_name, ROUND(AVG(rating),2) AS avg_rating, SUM(num_reviews) AS total_reviews FROM flipkart_other_products GROUP BY seller_name ORDER BY avg_rating DESC;
-- Q12: Sellers with more than 10000 reviews
SELECT seller_name, SUM(num_reviews) AS total_reviews FROM flipkart_other_products GROUP BY seller_name HAVING SUM(num_reviews) > 10000;
-- Q13: Discount price above average (subquery)
SELECT product_name, discount_price FROM flipkart_other_products WHERE discount_price > (SELECT AVG(discount_price) FROM flipkart_other_products);
-- Q14: Combine product tables with UNION ALL
SELECT product_id, product_name, category, brand, retail_price, discount_price, rating, num_reviews FROM flipkart_other_products
UNION ALL
SELECT product_id, product_name, category, brand, retail_price, discount_price, rating, num_reviews FROM category_catalog;
-- Q15: Join listings with the seller summary view
SELECT p.product_name, p.rating, p.num_reviews, p.stock_status, s.seller_avg_rating, s.seller_total_reviews FROM flipkart_other_products p JOIN seller_summary s ON p.seller_name = s.seller_name;
