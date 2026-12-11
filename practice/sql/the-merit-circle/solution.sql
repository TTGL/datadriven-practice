SELECT
  product_name,
  rating
FROM products
WHERE rating IS NOT NULL
ORDER BY rating, product_name
LIMIT 10
