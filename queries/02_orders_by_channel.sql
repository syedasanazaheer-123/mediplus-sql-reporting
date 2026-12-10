
-- Business question: How many orders came from each channel?

SELECT channel, COUNT(*) AS total_orders
FROM orders
WHERE date >= '2026-12-01' AND date <= '2026-12-31'
GROUP BY channel
ORDER BY total_orders DESC;
