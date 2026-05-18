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

1174. Immediate Food Delivery II
WITH cte AS (SELECT
    order_date, customer_pref_delivery_date,
    RANK() OVER (PARTITION BY customer_id ORDER by order_date) AS customer_order_rank
    FROM Delivery
)

SELECT ROUND(AVG( CASE WHEN order_date = customer_pref_delivery_date THEN 100 ELSE 0 END), 2) as  immediate_percentage
FROM cte
WHERE customer_order_rank = 1
;

550. Game Play Analysis IV

WITH CTE AS (

SELECT player_id, MIN(event_date) as initial_login
FROM Activity
GROUP BY player_id
)

SELECT ROUND(AVG(CASE WHEN A.event_date is NULL THEN 0 ELSE 1 END ), 2) as fraction
FROM CTE
LEFT JOIN Activity A
on CTE.player_id = A.player_id AND CTE.initial_login = DATE_SUB(A.event_date, INTERVAL 1 Day);

'Sorting and Grouping'
2356. Number of Unique Subjects Taught by Each Teacher
SELECT teacher_id, COUNT(DISTINCT(subject_id)) as cnt
FROM Teacher
GROUP BY teacher_id;


1141. User Activity for the Past 30 Days I
SELECT activity_date as day, COUNT(DISTINCT(user_id)) as active_users
FROM Activity
WHERE activity_date <= '2019-07-27' and activity_date >= DATE_SUB('2019-07-27', INTERVAL 29 DAY)
GROUP BY activity_date
;

1070. Product Sales Analysis III
WITH CTE AS (

SELECT
year,
quantity,
price,
product_id,
RANK() OVER (PARTITION by product_id ORDER BY year) as year_rank
FROM Sales
)

SELECT
product_id,
year as first_year,
quantity,
price
FROM CTE
where year_rank = 1;

596. Classes With at Least 5 Students
SELECT class
FROM Courses
GROUP BY class
HAVING COUNT(student) >= 5
;

1729. Find Followers Count
SELECT
user_id,
COUNT(follower_id) AS followers_count
FROM Followers
GROUP BY user_id
ORDER by user_id ASC
;

619. Biggest Single Number
SELECT
max(num) as num
FROM (Select num FROM MyNumbers GROUP BY num HAVING COUNT(num) = 1 ) AS Singles
;

1045. Customers Who Bought All Products
SELECT
customer_id
FROM Customer
GROUP BY customer_id
HAVING COUNT(DISTINCT(product_key)) = (SELECT COUNT(product_key) FROm PRODUCT)
;

'Advanced Select and Joins'
1731. The Number of Employees Which Report to Each Employee

SELECT
b.employee_id as employee_id,
b.name as name,
COUNT(*) as reports_count,
ROUND(AVG(a.age))as average_age
FROM Employees a
LEFT JOIN Employees b
on a.reports_to = b.employee_id
where b.employee_id is not NULL
GROUP BY b.employee_id
ORDER by b.employee_id
;

1789. Primary Department for Each Employee
SELECT
employee_id, department_id
FROM Employee
WHERE primary_flag = 'Y'

UNION

SELECT
employee_id, department_id
From Employee
GROUP BY employee_id
HAVING COUNT(employee_id) = 1
;

610. Triangle Judgement
SELECT
x, y, z,
CASE WHEN x+ y > z and x + z > y AND y+ z > x
    THEN 'Yes'
    ELSE 'No'
END as triangle
FROM Triangle;

180. Consecutive Numbers
WITH CTE AS (

    SELECT id, num,
    LAG(num, 1) OVER (order by id) as prev1,
    LAG(num, 2) OVER (order by id) as prev2
    FROM Logs
)

SELECT DISTINCT(num) as ConsecutiveNums
FROM CTE
where num = prev2 AND num = prev1
;

1164. Product Price at a Given Date
SELECT product_id, new_price as price
FROM Products
where (product_id, change_date) IN (
    Select product_id, MAX(change_date)
    From Products
    Where change_date <= '2019-08-16'
    GROUP BY product_id
)

UNION

SELECT product_id, 10 as price
From Products
where (product_id) NOT IN (
       Select product_id
    From Products
    Where change_date <= '2019-08-16'
    GROUP BY product_id
)
GROUP By product_id


1204. Last Person to Fit in the Bus
WITH CTE as (
    Select *,
    SUM(weight) OVER (order by turn) as rolling_sum
    FROM Queue
)

SELECT person_name FROM CTE
WHERE rolling_sum = (SELECT MAX(rolling_sum) FROM CTE where rolling_sum <= 1000)

1907. Count Salary Categories
SELECT
'Low Salary' as category,
SUM(CASE WHEN income < 20000 THEN 1 else 0 END) as accounts_count
FROM Accounts

UNION

SELECT
'Average Salary' as category,
SUM(CASE WHEN income <= 50000 AND income >= 20000 THEN 1 else 0 END) as accounts_count
FROM Accounts

Union

SELECT
'High Salary' as category,
SUM(CASE WHEN income > 50000 THEN 1 else 0 END) as accounts_count
FROM Accounts

'Subqueries'
1978. Employees Whose Manager Left the Company

SELECT a.employee_id FROM
Employees a
LEFT JOIN Employees b
ON a.manager_id = b.employee_id
where a.salary < 30000 AND b.employee_id is NULL AND a.manager_id is not NULL
order by a.employee_id
;

626. Exchange Seats
SELECT
(CASE WHEN id % 2 = 1 AND id + 1 in (Select id from Seat) THEN id + 1
      WHEN id % 2 = 0 THEN id - 1
      ELSE id END) as id,
student
FROM Seat
Order by id ASC;

1341. Movie Rating
WITH CTE as (
    SELECT R.movie_id, M.title, R.user_id, U.name, R.rating, R.created_at
    FROM MovieRating R
    LEFT JOIN Movies M ON R.movie_id = M.movie_id
    LEFT JOIN Users U ON R.user_id = U.user_id
)

SELECT name as results
FROM
    (
    SELECT name,
        ROW_NUMBER() OVER (ORDER by COUNT(*) DESC, name ASC) as row_num
    FROM CTE
    GROUP BY user_id
    ) ranked
WHERE row_num = 1

UNION ALL

Select title as results
FROM (
    SELECT  title,
        ROW_NUMBER() OVER (ORDER by AVG(rating) DESC, title ASC) as row_num
    FROM CTE
    WHERE created_at >= '2020-02-01' AND created_at < '2020-03-01'
    GROUP BY movie_id

 ) ranked
 where row_num = 1
;
1321. Restaurant Growth
WITH CTE as (
SELECT visited_on, SUM(amount) as daily_amount
FROm Customer
GROUP BY visited_on
),

windowed AS (
    SELECT visited_on,
SUM(daily_amount) OVER (ORDER by visited_on ROWS BETWEEN 6 preceding and current row) as amount,
ROUND(AVG(daily_amount) OVER (ORDER BY visited_on ROWS BETWEEN 6 PRECEDING AND CURRENT ROW), 2) as average_amount
FROM CTE
)

SELECT * FROM windowed
WHERE visited_on >= (SELECT min(visited_on) + INTERVAL 6 DAY FROM Customer);


602. Friend Requests II: Who Has the Most Friends
With cte As (
    SELECT requester_id as id FROM RequestAccepted

UNION ALL

SELECT accepter_id as id from RequestAccepted

)

Select id, count(id) as num from cte group by id
ORDER by num DESC LIMIT 1

585. Investments in 2016
WITH CTE as (
    SELECT pid
    FROM Insurance
    GROUP BY lat, lon
    HAVING COUNT(*) = 1
)

SELECT ROUND(SUM(tiv_2016), 2) as tiv_2016
FROM Insurance
where tiv_2015 in (Select tiv_2015 FROM Insurance GROUP BY tiv_2015 HAVING COUNT(tiv_2015) > 1)
AND pid in (SELECT pid from CTE)

185. Department Top Three Salaries
WITH CTE As (
    SELECT
    -- E.id as employee_id,
    E.name as Employee,
    E.salary as Salary,
    -- E.departmentId as emp_dep_id,
    D.name as Department,
    DENSE_RANK() OVER (PARTITION by E.departmentId ORDER BY E.salary DESC) as salary_rank
    From Employee E
    LEFT JOIN Department D ON
    E.departmentID = D.id

)
SELECT Employee, Salary, Department FROM CTE WHERE salary_rank <= 3

'Advanced String Functions / Regex / Clause'

1667. Fix Names in a Table
SELECT user_id,
CONCAT(UPPER(SUBSTRING(name, 1, 1)), LOWER(SUBSTRING(name, 2, 1000))) as name
FROM USers
ORDER by user_id;

1527. Patients With a Condition
SELECT *
FROM Patients
Where conditions REGEXP '(^| )DIAB1'
;

196. Delete Duplicate Emails
-- USE DELETE, not select
-- DELETE All duplicate emails
--     keep one email with the smallest Id
-- Create a query to get all the min IDS for a given email
-- Delete all emails where the ID doesn't match that

DELETE FROM Person where id not in (
    Select id from (
    SELECT min(id) as id FROM Person GROUP By email
    ) as ids_to_keep

    )
;
176. Second Highest Salary
with rank_table as (
    SELECT id, salary,
    DENSE_RANK() OVER (ORDER by salary DESC) as salary_rank
    FROM Employee
)

SELECT
MAX(salary) as SecondHighestSalary
FROM rank_table
Where salary_rank = 2
;



1484. Group Sold Products By The Date
-- No primary key, duplicates allowed
-- output = Date, num_sold, concat(product)
-- It should be distinct products I'd imagine

SELECT
sell_date,
COUNT(DISTINCT(product)) as num_sold,
GROUP_CONCAT(DISTINCT(product)) as products
FROM Activities
GROUP BY sell_date

1327. List the Products Ordered in a Period
# Write your MySQL query statement below
-- At least 100 units ordered in Feb 2020, and their amount
-- ordered by any order
-- Output (product_name, unit)

-- Strategy
-- 1) Left join Products, Orders -> filter by order_date using range operators, SUM(units), having sum >= 100

Select product_name, SUM(unit) as unit
FROM Products P
LEft JOIN Orders O
ON P.product_id = O.product_id
WHERE order_date >= '2020-02-01' and order_date < '2020-03-01'
GROUP BY P.product_id
HAVING SUM(unit) >= 100

1517. Find Users With Valid E-Mails
SELECT * from Users where mail REGEXP  '^[a-zA-Z][[:alnum:]_.-]*@leetcode\\.com$' COLLATE utf8mb4_bin;
