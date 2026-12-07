SELECT
  user_id,
  MAX(
    CASE
      WHEN lower(d.device_type) = 'mobile'
        THEN session_duration_sec
      ELSE NULL
    END
  ) AS longest_mobile,
  MAX(
    CASE
      WHEN lower(d.device_type) = 'desktop'
        THEN session_duration_sec
      ELSE NULL
    END
  ) AS longest_desktop
FROM user_sessions us
JOIN devices d
ON us.device_id = d.device_id
WHERE EXTRACT(YEAR FROM session_start) = 2025 
GROUP BY user_id
