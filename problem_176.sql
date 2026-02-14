DROP TABLE IF EXISTS Employee;

CREATE TABLE Employee (
    id int PRIMARY KEY,
    salary int
);


INSERT INTO Employee (
    id,
    salary
) VALUES
(1, 100),
(2, 200),
(3, 300);


SELECT
    id,
    salary,
    RANK() OVER (ORDER BY salary DESC) salary_rank
from Employee
WHERE salary_rank = 2;
