SELECT
  DISTINCT sender_id
FROM chat_msgs cm
WHERE EXISTS (SELECT 1 FROM chat_msgs cm1
              WHERE cm.sender_id = cm1.sender_id
                AND channel = '#engineering')
  AND EXISTS (SELECT 1 FROM chat_msgs cm2
              WHERE cm.sender_id = cm2.sender_id
                AND channel = '#data-team')
