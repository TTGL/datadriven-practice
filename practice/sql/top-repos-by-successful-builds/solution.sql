SELECT
  repo_name,
  COUNT(*) as success_count
FROM ci_builds
WHERE lower(status) = 'success'
GROUP BY repo_name
ORDER BY success_count
