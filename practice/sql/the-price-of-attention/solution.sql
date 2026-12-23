SELECT
    ad_campaign,
    SUM(revenue) as total_revenue
FROM ad_impressions
GROUP BY ad_campaign
