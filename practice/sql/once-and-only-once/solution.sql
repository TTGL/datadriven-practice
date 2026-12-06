SELECT
  endpoint,
  MAX(latency) AS rarest_highest
FROM api_calls
GROUP BY endpoint
ORDER BY rarest_highest DESC
