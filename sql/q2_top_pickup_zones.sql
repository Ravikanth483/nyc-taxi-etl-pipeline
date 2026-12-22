-- Q2. Which 10 pickup zones bring in the most revenue?
SELECT
    z.borough,
    z.zone_name,
    COUNT(*)                   AS trips,
    ROUND(SUM(t.total_amount)) AS revenue,
    ROUND(AVG(t.total_amount), 2) AS avg_trip_value
FROM fact_trips t
JOIN dim_zone z ON t.PULocationID = z.zone_id
GROUP BY z.borough, z.zone_name
ORDER BY revenue DESC
LIMIT 10;
