SELECT
  product_id,
  product_name
FROM products p
WHERE p.in_stock = 1 OR EXISTS (SELECT
                                  1
                                FROM transactions t
                                WHERE t.product_id = p.product_id
                                  AND transaction_date BETWEEN CURRENT_DATE()-7 AND CURRENT_DATE()
                                )
