-- Q5. Daily revenue with a 7-day moving average (smooths out weekday/weekend swings).
WITH daily AS (
    SELECT
        pickup_date,
        pickup_weekday,
        COUNT(*)          AS trips,
        SUM(total_amount) AS revenue
    FROM fact_trips
    GROUP BY pickup_date, pickup_weekday
)
SELECT
    pickup_date,
    pickup_weekday,
    trips,
    ROUND(revenue) AS revenue,
    ROUND(AVG(revenue) OVER (ORDER BY pickup_date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW)) AS revenue_7day_avg
FROM daily
ORDER BY pickup_date;
