WITH changes AS (
  SELECT *,
    LAG(total_employees) OVER (ORDER BY quarter) AS previous_employees,
    LAG(hotel_occupancy_pct) OVER (ORDER BY quarter) AS previous_hotel_pct
  FROM tourism
)
SELECT quarter, total_employees,
  total_employees - previous_employees AS employment_change_qoq,
  ROUND(100.0 * (total_employees - previous_employees) / NULLIF(previous_employees, 0), 2) AS employment_change_qoq_pct,
  ROUND(hotel_occupancy_pct - previous_hotel_pct, 1) AS hotel_change_qoq_pp
FROM changes ORDER BY quarter;
