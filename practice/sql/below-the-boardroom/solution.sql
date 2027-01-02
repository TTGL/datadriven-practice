WITH cte AS (
  SELECT
    e.*,
    DENSE_RANK() OVER (ORDER BY e.salary DESC) AS rnk
  FROM employees e
)
SELECT
  employee_id,
  emp_name,
  department,
  salary
FROM cte
WHERE rnk = 3
