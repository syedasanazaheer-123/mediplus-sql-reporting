
-- Business question: How many visits came from each channel?

SELECT channel, COUNT(*) AS total_visits
FROM visits
WHERE date >= '2026-12-01' AND date <= '2026-12-31'
GROUP BY channel
ORDER BY total_visits DESC;
