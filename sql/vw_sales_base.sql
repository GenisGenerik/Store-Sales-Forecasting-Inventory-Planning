CREATE VIEW vw_sales_base AS
SELECT
    t.id,
    t.date,
    t.store_nbr,
    s.city,
    s.state,
    s.type AS store_type,
    s.cluster,
    t.family,
    t.sales,
    t.onpromotion
FROM train AS t
INNER JOIN stores AS s
    ON t.store_nbr = s.store_nbr;