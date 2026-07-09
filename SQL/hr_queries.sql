-- HR Analytics Analytical Queries

-- 1. Total Employees
SELECT COUNT(*) AS TotalEmployees
FROM employees;

-- 2. Attrition Count & Rate
SELECT Attrition,
       COUNT(*) AS Count,
       ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM employees), 2) AS Percentage
FROM employees
GROUP BY Attrition;

-- 3. Average Monthly Salary
SELECT ROUND(AVG(MonthlyIncome), 2) AS AverageSalary
FROM employees;

-- 4. Department-wise Employees
SELECT Department,
       COUNT(*) AS EmployeeCount,
       ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM employees), 2) AS Percentage
FROM employees
GROUP BY Department
ORDER BY EmployeeCount DESC;

-- 5. Attrition by Department
SELECT Department,
       Attrition,
       COUNT(*) AS Count,
       ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(PARTITION BY Department), 2) AS AttritionRateWithinDept
FROM employees
GROUP BY Department, Attrition
ORDER BY Department, Attrition;

-- 6. Average Salary by Department
SELECT Department,
       ROUND(AVG(MonthlyIncome), 2) AS AverageSalary
FROM employees
GROUP BY Department
ORDER BY AverageSalary DESC;

-- 7. Gender Distribution
SELECT Gender,
       COUNT(*) AS Count,
       ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM employees), 2) AS Percentage
FROM employees
GROUP BY Gender;

-- 8. Overtime Analysis (Impact on Attrition)
SELECT OverTime,
       Attrition,
       COUNT(*) AS Count,
       ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(PARTITION BY OverTime), 2) AS AttritionRate
FROM employees
GROUP BY OverTime, Attrition
ORDER BY OverTime, Attrition;

-- 9. Job Role Analysis (Workforce Breakdown)
SELECT JobRole,
       COUNT(*) AS EmployeeCount,
       ROUND(AVG(MonthlyIncome), 2) AS AverageSalary,
       SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS AttritionCount,
       ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS AttritionRate
FROM employees
GROUP BY JobRole
ORDER BY EmployeeCount DESC;

-- 10. Top Paid Employees
SELECT EmployeeNumber,
       JobRole,
       Department,
       MonthlyIncome
FROM employees
ORDER BY MonthlyIncome DESC
LIMIT 10;
