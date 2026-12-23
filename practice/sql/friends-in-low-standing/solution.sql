WITH cte as (
  SELECT
    u.account_status,
    COUNT(transaction_id) AS transaction_count,
    COUNT(DISTINCT u.user_id) AS user_count,
    # Must be total_amount * amount
    SUM(total_amount) AS revenue
  FROM users u
  LEFT JOIN transactions t
    ON u.user_id = t.user_id
  GROUP BY u.account_status
)
SELECT
  *
FROM cte
WHERE transaction_count >= 50
ORDER BY revenue DESC
