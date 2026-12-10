SELECT
    DISTINCT u.user_id
FROM users u
JOIN event_data e
    on e.user_id = u.user_id
WHERE lower(event_type) = 'purchase' 
ORDER BY u.user_id
