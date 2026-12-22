-- Q4. How do people pay, and what share of trips is each method?
SELECT
    payment_name,
    COUNT(*) AS trips,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct_of_trips,
    ROUND(AVG(total_amount), 2) AS avg_total
FROM fact_trips
GROUP BY payment_name
ORDER BY trips DESC;
