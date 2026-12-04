# Business Insights Report - Flipkart Product Analytics
Figures are from other_products (33,334 listings) unless stated.

## Key numbers
- Average rating: 3.99. Average retail price: 97,533 (after median filling). Average discount price: 49,926.
- Average discount: 49.54% on the 32,895 rows with a valid discount (48.64% if the 439 negative rows are included).
- Stock: 69.7% In Stock, 20.1% Limited Stock, 10.2% Out of Stock.
- Rating category: Average 46.6%, Good 27.1%, Excellent 26.4%.

## Findings and actions
1. **Electronics has the most listings** (19,882; Fashion 6,571; Sports 6,442). Audio is the largest sub-category (6,553). Action: plan Electronics inventory first.
2. **Discounts are almost identical across categories** (49.4% to 49.7%). Action: test category-specific discounting instead of one level everywhere.
3. **Ratings are almost identical across categories, brands and sellers** (about 3.97 to 4.01). Rating alone does not separate performers.
4. **Rating and review count show almost no relationship** (correlation 0.017).
5. **Three sellers hold the most listings:** OmniTechRetail (6,636), SuperComNet (6,610), PrimeSportsHub (6,603), about twice each of the others. Action: monitor dependence on them.
6. **10.2% of listings are out of stock.** Action: prioritise restocking highly reviewed items.

## Data quality issues
- retail_price was missing in 1,666 rows and rating in 1,000 rows; filled with sub-category median as required.
- In 439 of the filled rows the median retail price is below the discount price, giving a negative discount.
- In category_catalog, 15,412 of 33,333 rows have discount price above retail price, and 32,989 have a discount percentage that does not match the prices. Pricing conclusions should not rely on this table.
- Product names often do not match their brand or category, and differences between groups are very small. The data may be synthetic, so conclusions are limited.
