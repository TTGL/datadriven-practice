SELECT
  p.category,
  AVG(total_amount) as avg_amount
FROM transactions t
JOIN products p
ON t.product_id = p.product_id
GROUP BY p.category
ORDER BY avg_amount DESC
LIMIT 3
