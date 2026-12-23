WITH cte_totals AS (
  SELECT
    job_name,
    SUM(rows_done) as total_processed
  FROM batch_jobs
  GROUP BY job_name
)
SELECT
  job_name,
  RANK() OVER (ORDER BY total_processed DESC) as rnk
FROM cte_totals
ORDER BY rnk
LIMIT 5
