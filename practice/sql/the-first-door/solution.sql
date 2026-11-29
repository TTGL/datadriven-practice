WITH cte AS (
  SELECT
    ed.*,
    ROW_NUMBER() OVER (PARTITION BY user_id
                       ORDER BY event_ts, received_ts) as rn
  FROM app_event_deliveries ed
  WHERE user_id IS NOT NULL
)
SELECT
  user_id,
  event_name as first_event
FROM cte
WHERE rn = 1
