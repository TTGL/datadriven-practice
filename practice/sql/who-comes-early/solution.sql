WITH monthly AS (
  SELECT
    EXTRACT(YEAR FROM CAST(signup_date AS DATE)) AS year,
    EXTRACT(MONTH FROM CAST(signup_date AS DATE)) AS month,
    COUNT(user_id) AS monthly_signups
  FROM users
  WHERE month BETWEEN 1 and 7
  GROUP BY year, month
)
SELECT
  year AS signup_year,
  SUM(monthly_signups) / 7.0 AS avg_monthly_signups
FROM monthly
GROUP BY signup_year
