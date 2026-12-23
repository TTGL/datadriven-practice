WITH cte AS (
  SELECT
    call_id,
    status,
    CASE
      WHEN EXTRACT(HOUR FROM call_time) < 12
        THEN 'Morning'
      WHEN EXTRACT(HOUR FROM call_time) BETWEEN 12 AND 15
        THEN 'Early Afternoon'
      ELSE
        'Late Afternoon'
    END AS time_segment,
    CASE
      WHEN EXTRACT(HOUR FROM call_time) < 12
        THEN 12
      WHEN EXTRACT(HOUR FROM call_time) BETWEEN 12 AND 15
        THEN 4
      ELSE
        8
    END AS time_segment_len
  FROM api_calls
  WHERE err_msg IS NOT NULL
),
cte_groupped AS (
  SELECT
    status,
    time_segment,
    time_segment_len,
    COUNT(call_id) AS call_count,
    COUNT(call_id) / CAST(time_segment_len AS DOUBLE) AS failures_per_hour
  FROM cte
  GROUP BY status, time_segment, time_segment_len
),
cte_anriched AS (
  SELECT
    *,
    DENSE_RANK() OVER (ORDER BY failures_per_hour DESC) AS rnk
  FROM cte_groupped
)
SELECT
  status,
  time_segment,
  call_count,
  failures_per_hour
FROM cte_anriched
WHERE rnk < 5
