use financehub;

SELECT
CONCAT(c.first_name, ' ', c.last_name)  AS customer_name,
c.risk_profile,
SUM(a.current_balance) AS total_balance,
ROUND(
	PERCENT_RANK() OVER (
	PARTITION BY c.risk_profile #rank is scoped within each risk group
	ORDER BY SUM(a.current_balance)
) * 100, 2)AS percentile_rank
FROM Customers c
JOIN Accounts a  ON c.customer_id = a.customer_id
WHERE a.account_status = 'Active'
GROUP BY
    c.customer_id,
    c.first_name,
    c.last_name,
    c.risk_profile
ORDER BY c.risk_profile, percentile_rank DESC;
