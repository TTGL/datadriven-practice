WITH cte AS (
  SELECT
    platform,
    SUM(
      CASE
        WHEN opened = 1
          THEN 1
        ELSE 0
      END 
    ) AS confirmation_cnt,
    SUM(
      CASE
        WHEN opened = 0
          THEN 1
        ELSE 0
      END 
    ) AS ignored_cnt,
    COUNT(*) AS total
  FROM push_notifs_2fa
  WHERE status = 'delivered'
  GROUP BY platform
)
SELECT
  platform,
  ROUND(CAST(confirmation_cnt AS DOUBLE) / total, 2) AS confirmation_rate,
  ROUND(CAST(ignored_cnt AS DOUBLE) / total, 2) AS ignored_rate
FROM cte
ORDER BY confirmation_rate DESC
