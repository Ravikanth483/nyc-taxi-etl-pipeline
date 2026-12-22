-- Q3. How are airport trips different from other trips?
SELECT
    CASE WHEN z.zone_name IN ('JFK Airport', 'LaGuardia Airport', 'Newark Airport')
         THEN 'Airport pickup' ELSE 'Other pickup' END AS trip_type,
    COUNT(*)                          AS trips,
    ROUND(AVG(t.trip_distance), 1)    AS avg_miles,
    ROUND(AVG(t.trip_duration_min), 1) AS avg_minutes,
    ROUND(AVG(t.total_amount), 2)     AS avg_total,
    ROUND(AVG(t.tip_pct), 1)          AS avg_tip_pct_card
FROM fact_trips t
JOIN dim_zone z ON t.PULocationID = z.zone_id
GROUP BY trip_type
ORDER BY trips DESC;
