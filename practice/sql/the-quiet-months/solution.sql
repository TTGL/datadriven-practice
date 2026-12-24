WITH revenue_per_month AS (
  SELECT
    user_id,
    EXTRACT(YEAR FROM transaction_date) AS revenue_year,
    EXTRACT(MONTH FROM transaction_date) AS revenue_month,    
    CASE
      WHEN EXTRACT(MONTH FROM transaction_date) = 12
        THEN EXTRACT(YEAR FROM transaction_date) + 1
      ELSE EXTRACT(YEAR FROM transaction_date)
    END AS comp_revenue_year,
    CASE
      WHEN EXTRACT(MONTH FROM transaction_date) = 12
        THEN 1
      ELSE EXTRACT(MONTH FROM transaction_date) + 1
    END AS comp_revenue_month,
    SUM(total_amount) as revenue
  FROM transactions
  GROUP BY user_id, revenue_year, revenue_month
)
SELECT
  m.user_id,
  m.revenue_year,
  m.revenue_month,
  m.revenue,
  m.revenue - COALESCE(prm.revenue, 0) AS revenue_change
FROM revenue_per_month m
LEFT JOIN revenue_per_month prm
  ON m.user_id = prm.user_id
  AND m.revenue_year = prm.comp_revenue_year
  AND m.revenue_month = prm.comp_revenue_month
