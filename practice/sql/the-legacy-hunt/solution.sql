SELECT
    DISTINCT TO_DATE(start_at) as run_date
FROM data_pipes
WHERE start_at < TO_DATE('01-05-2026', 'DD-MM-YYYY')
