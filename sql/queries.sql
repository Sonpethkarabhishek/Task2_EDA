-- 1. Top 5 products by sales
SELECT Description, SUM(TotalSales) AS Total
FROM sales
GROUP BY Description
ORDER BY Total DESC
LIMIT 5;

-- 2. Monthly sales trend
SELECT Month, SUM(TotalSales) AS Total
FROM sales
GROUP BY Month
ORDER BY Month;

-- 3. Top countries by sales
SELECT Country, SUM(TotalSales) AS Total
FROM sales
GROUP BY Country
ORDER BY Total DESC
LIMIT 5;

-- 4. Average order value
SELECT AVG(TotalSales) FROM sales;

-- 5. Total sales
SELECT SUM(TotalSales) FROM sales;