-- SQLite: run against outputs/data.sqlite
SELECT market, SUM(revenue) AS revenue, SUM(profit) AS profit FROM records GROUP BY market;

SELECT month, SUM(revenue) AS revenue FROM records GROUP BY month ORDER BY month;