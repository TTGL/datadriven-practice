SELECT
    server_name,
    COUNT(log_id) AS error_count
FROM server_logs
WHERE lower(log_level) = 'error'
GROUP BY server_name
ORDER BY error_count DESC, server_name
LIMIT 1
