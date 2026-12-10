
-- Business question: How much sales revenue did each channel generate?

SELECT
    channel,
    COUNT(*) AS total_orders,
    SUM(amount) AS total_sales
FROM orders
WHERE date >= '2026-12-01' AND date <= '2026-12-31'
GROUP BY channel
ORDER BY total_sales DESC;
