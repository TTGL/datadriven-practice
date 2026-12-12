SELECT
  u.user_id,
  u.username,
  u.email,
  COUNT(p.view_id) AS total_views
FROM users u
JOIN page_views p
  ON u.user_id = p.user_id
WHERE DATE(p.viewed_at) BETWEEN CURRENT_DATE() - 60 AND CURRENT_DATE()
  AND NOT EXISTS (SELECT
                    1
                  FROM transactions t
                  WHERE t.user_id = u.user_id)
GROUP BY u.user_id, u.username, u.email
HAVING COUNT(p.view_id) > 10
ORDER BY total_views DESC, username
