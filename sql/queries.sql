-- Top Products

SELECT Description,
SUM(Quantity * UnitPrice) AS Revenue
FROM ecommerce
GROUP BY Description
ORDER BY Revenue DESC
LIMIT 10;

------------------------------------------------

-- Monthly Revenue

SELECT
DATE_FORMAT(InvoiceDate, '%Y-%m') AS Month,
SUM(Quantity * UnitPrice) AS Revenue
FROM ecommerce
GROUP BY Month
ORDER BY Month;