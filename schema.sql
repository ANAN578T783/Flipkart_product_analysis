CREATE DATABASE IF NOT EXISTS flipkart_db;
USE flipkart_db;
DROP TABLE IF EXISTS flipkart_other_products, category_catalog, seller_performance;
CREATE TABLE flipkart_other_products (
 product_id INT AUTO_INCREMENT PRIMARY KEY, product_name VARCHAR(500), category VARCHAR(255), sub_category VARCHAR(255), brand VARCHAR(255),
 retail_price FLOAT, discount_price FLOAT, discount_percentage FLOAT, discount_amount FLOAT, price_difference FLOAT,
 rating FLOAT, num_reviews INT, seller_name VARCHAR(255), stock_status VARCHAR(50), rating_category VARCHAR(50));
CREATE TABLE category_catalog (
 product_id INT AUTO_INCREMENT PRIMARY KEY, product_name VARCHAR(500), category VARCHAR(255), sub_category VARCHAR(255), brand VARCHAR(255), retail_price FLOAT, discount_price FLOAT,
 discount_percentage FLOAT, discount_amount FLOAT, rating FLOAT, num_reviews INT, product_url TEXT);
CREATE TABLE seller_performance (
 row_id INT AUTO_INCREMENT PRIMARY KEY, product_id INT, product_name VARCHAR(500), rating FLOAT, num_reviews INT,
 stock_status VARCHAR(50), rating_category VARCHAR(50), seller_name VARCHAR(255));
CREATE OR REPLACE VIEW seller_summary AS
 SELECT seller_name, ROUND(AVG(rating),2) AS seller_avg_rating, SUM(num_reviews) AS seller_total_reviews
 FROM flipkart_other_products GROUP BY seller_name;
