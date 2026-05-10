# Write your MySQL query statement below
SELECT E1.name AS Employee
FROM Employee AS E1
LEFT JOIN Employee as E2
ON E1.managerID = E2.id
where E1.managerID IS NOT Null AND E1.salary > E2.salary;