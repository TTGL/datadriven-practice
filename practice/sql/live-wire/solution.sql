WITH cte AS (
  SELECT
    ff.*,
    ROW_NUMBER() OVER (PARTITION BY flag_name ORDER BY updated DESC) AS rn
  FROM feat_flags ff
)
SELECT
  flag_name,
  owner,
  enabled,
  updated AS last_changed
FROM cte
WHERE rn = 1
ORDER BY last_changed DESC
