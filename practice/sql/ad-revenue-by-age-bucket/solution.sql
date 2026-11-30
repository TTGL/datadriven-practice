SELECT
  u.age_bucket,
  SUM(revenue) as total_revenue
FROM users u
JOIN ad_impressions a
  ON u.user_id = a.user_id
WHERE u.age_bucket IS NOT NULL
GROUP BY u.age_bucket
ORDER BY total_revenue DESC
