-- Q1. When is demand highest? Trips and average fare by hour of the day.
SELECT
    pickup_hour,
    COUNT(*)                     AS trips,
    ROUND(AVG(fare_amount), 2)   AS avg_fare,
    ROUND(AVG(avg_speed_mph), 1) AS avg_speed_mph
FROM fact_trips
GROUP BY pickup_hour
ORDER BY pickup_hour;
