CREATE VIEW vw_sales_analysis AS
SELECT
    sb.id,
    sb.date,
    sb.store_nbr,
    sb.family,
    sb.sales,
    sb.onpromotion,
    sb.city,
    sb.state,
    sb.type AS store_type,
    sb.cluster,
    sc.year,
    sc.month,
    sc.day,
    sc.day_of_week,
    sc.is_weekend,
    sc.is_holiday,
    sc.holiday_type,
    sc.transferred,
    sc.dcoilwtico,
    sc.transactions
FROM vw_sales_base AS sb
LEFT JOIN vw_sales_calendar AS sc
    ON sb.date = sc.date
    AND sb.store_nbr = sc.store_nbr;