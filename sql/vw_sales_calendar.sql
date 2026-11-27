CREATE OR ALTER VIEW vw_sales_calendar AS
SELECT
    c.date,
    YEAR(c.date) AS year,
    MONTH(c.date) AS month,
    DAY(c.date) AS day,
    DATEPART(WEEKDAY, c.date) AS day_of_week,
    CASE
        WHEN DATEDIFF(DAY, '19000101', c.date) % 7 IN (5, 6)
        THEN 1
        ELSE 0
    END AS is_weekend,
    CASE
        WHEN h.date IS NOT NULL THEN 1
        ELSE 0
    END AS is_holiday,
    h.type AS holiday_type,
    h.transferred,
    o.dcoilwtico,
    tr.transactions,
    s.store_nbr
FROM (
    SELECT DISTINCT date
    FROM train
) AS c
CROSS JOIN stores AS s
LEFT JOIN holidays_events AS h
    ON c.date = h.date
LEFT JOIN oil AS o
    ON c.date = o.date
LEFT JOIN transactions AS tr
    ON c.date = tr.date
    AND s.store_nbr = tr.store_nbr;