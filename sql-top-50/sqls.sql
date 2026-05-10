'Select'

1757: Recycle and low fat products
SELECT product_id from Products where low_fats = 'Y' AND recyclable = 'Y';

584: Find customer refree
SELECT name from Customer where referee_id != 2 or referee_id is null;

595 Big Countries
SELECT name, population, area from World where area >= 3000000 OR  population >= 25000000;

1148 Article Views I
SELECT DISTINCT author_id as 'id' from Views WHERE author_id = viewer_id Order BY author_id asc;

1683. Invalid Tweets
SELECT tweet_id from Tweets where LENGTH(content) > 15;

'Basic Joins'
1378 Replace Employee ID with Unique Identifier
SELECT unique_id, name from  Employees LEFT JOIN EmployeeUNI ON Employees.id = EmployeeUNI.id;

1068 Product Sales Analysis I
SELECT product_name, year, price FROM Sales LEFT JOIN Product ON Sales.product_id = Product.product_id;

1581 Customers who visited but did not make a transaction
SELECT Visits.customer_id, COUNT(customer_id) AS count_no_trans from Visits
LEFT JOIN Transactions ON Visits.visit_id = Transactions.visit_id
WHERE transaction_id is NULL
GROUP BY Visits.customer_id

197 Rising Temperature
SELECT b.id as Id from Weather as a
INNER JOIN Weather as b on a.recordDate =  DATE_SUB(b.recordDate, INTERVAL 1 DAY) WHERE b.temperature > a.temperature;

1661 Average Time of Process per Machine
SELECT a.machine_id, ROUND(AVG(b.timestamp - a.timestamp), 3) as processing_time FROM Activity as A INNER JOIN Activity as B
ON a.machine_id = b.machine_id
AND a.process_id = b.process_id
AND a.activity_type != b.activity_type
where a.activity_type != 'end'
GROUP BY machine_id;

577 Employee Bonus
SELECT E.name, B.bonus FROM Employee as E
LEFT JOIN Bonus as B on E.empID = B.empID
where B.bonus is NULL OR B.bonus < 1000;

1280 Students and Examinations
SELECT Stu.student_id, Stu.student_name, Su.subject_name as subject_name, COUNT(E.subject_name) as attended_exams
from Students Stu
CROSS JOIN Subjects Su
LEFT JOIN Examinations E ON Stu.student_id = E.student_id AND Su.subject_name = E.subject_name
GROUP BY Stu.student_id, Su.subject_name
ORDER BY Stu.student_id, Su.subject_name
;

570 Managers with at least 5 direct reports
# Write your MySQL query statement below
SELECT b.name FROM Employee as a
INNER JOIN Employee as b
ON a.managerID = b.id
GROUP BY b.id
HAVING COUNT(b.id) >= 5
;

1934. Confirmation Rate
SELECT S.user_id,
ROUND(AVG(CASE when C.action = 'confirmed' THEN 1 else 0 END), 2) as confirmation_rate
FROM Signups S
LEFT JOIN Confirmations C
ON S.user_id = C.user_id
GROUP BY S.user_id
;

'Basic Aggregate Functions'
620. Not boring movies
SELECT * from Cinema
WHERE id % 2 = 1 AND description != 'boring'
ORDER by rating desc;

1251. Average Selling Price
SELECT P.product_id,
COALESCE(ROUND( SUM(U.units*P.price)/SUM(U.units), 2), 0) as average_price
From Prices P
LEFT JOIN UnitsSold U
On (U.purchase_date >= P.start_date AND U.purchase_date <= P.end_date AND U.product_id = P.product_id)
GROUP BY P.product_id
;

1075. Project Employees I
SELECT P.project_id, ROUND(AVG(E.experience_years), 2) as average_years
FROM Project P
INNER JOIN Employee E
ON P.employee_id = E.employee_id
GROUP BY P.project_id;

1633. Percentage of Users Attended a Contest
SELECT contest_id,
ROUND(100*COUNT(contest_id) /  (SELECT COUNT(*) FROM Users), 2) as percentage
FROM Register
GROUP By contest_id
ORDER By percentage DESC, contest_id ASC

1211. Queries Quality and Percentage
SELECT query_name,
ROUND(AVG(rating/position), 2) as quality,
ROUND(AVG(CASE WHEN rating < 3 THEN 100 ELSE 0 END), 2 ) as poor_query_percentage
FROM Queries
GROUP By query_name

1193. Monthly Transactions 1
SELECT DATE_FORMAT(trans_date, '%Y-%m') As month, country,
COUNT(*) as trans_count,
COUNT(CASE WHEN state = 'approved' THEN 1 END) as approved_count,
SUM(amount) as trans_total_amount,
SUM(CASE WHEN state = 'approved' THEN amount ELSE 0 END) as approved_total_amount
from Transactions
GROUP BY month, country
;

'Advanced String Functions / Regex / Clause'
1517
SELECT * from Users where mail REGEXP  '^[a-zA-Z][[:alnum:]_.-]*@leetcode\\.com$' COLLATE utf8mb4_bin;
