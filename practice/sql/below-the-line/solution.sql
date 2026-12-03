SELECT
  COUNT(check_id) as low_severity_count
FROM dq_checks
WHERE LOWER(severity) LIKE 'low'
  AND EXTRACT(YEAR FROM run_at) = 2026
