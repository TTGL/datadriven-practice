SELECT
  197 AS user_id,
  ci.content_id,
  ci.duration_seconds
FROM content_items ci
WHERE duration_seconds <= (SELECT
                             AVG(session_duration_sec)
                           FROM user_sessions us
                           WHERE us.user_id = 197)
