WITH cte as (
  SELECT
    sender_id,
    reply_to
  FROM chat_msgs
  WHERE reply_to IS NOT NULL
  GROUP BY sender_id, reply_to
)
SELECT sender_id AS user_a, reply_to AS user_b FROM cte
UNION
SELECT reply_to AS user_a, sender_id AS user_b FROM cte
