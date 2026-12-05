WITH cte AS (
  SELECT
    flag_name,
    owner,
    enabled,
    updated,
    ROW_NUMBER() OVER (PARTITION BY flag_name ORDER BY updated DESC) AS rn
  FROM feat_flags
)
SELECT
  flag_name,
  owner,
  enabled,
  updated AS last_changed
FROM cte
WHERE rn = 1
ORDER BY last_changed DESC
