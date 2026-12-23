-- جدول events فقط جزئیات بزرگی حداقل 4.5 را دارد.
-- country_totals و yearly_totals تمام داده پاک‌شده را پوشش می‌دهند.

SELECT * FROM country_totals ORDER BY count DESC LIMIT 10;

SELECT year, count, mean_magnitude FROM yearly_totals ORDER BY year;

SELECT c.country, COUNT(*) AS count, AVG(e.magnitude) AS mean_magnitude
FROM events AS e
JOIN locations AS l ON e.location_id = l.location_id
JOIN countries AS c ON l.country_id = c.country_id
GROUP BY c.country
ORDER BY count DESC;

SELECT e.date, e.magnitude, e.depth, e.nearby_place, c.country
FROM events AS e
JOIN locations AS l ON e.location_id = l.location_id
JOIN countries AS c ON l.country_id = c.country_id
WHERE e.magnitude >= 6 AND e.year BETWEEN 2010 AND 2022
ORDER BY e.magnitude DESC
LIMIT 20;

PRAGMA foreign_key_check;
