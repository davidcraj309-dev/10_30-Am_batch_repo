# MySQL Fresher Interview Revision Notes

Use each example in the database named in its section. Read the question, write the query from memory, then explain what one output row represents.

## Which file to use

| File | Topics to revise |
|---|---|
| teachers_practice.sql | Database and table setup, SELECT, INSERT, DELETE, LIKE |
| college_practice_db.sql | ALTER, UPDATE, filters, DISTINCT, sorting, LIMIT, NULL, aggregates, grouping |
| employee_db.sql | Salary filters, aggregates, GROUP BY, HAVING |
| student_marks_joins.sql | Student and marks tables, constraints, duplicate-value checks |
| employees.department.sql | HR schema, foreign keys and sample data |
| HR_Multi_Table_Joins.sql | INNER, LEFT, RIGHT, multi-table joins and a FULL OUTER JOIN workaround |
| jee_employees.sql | Employee table and views. Its sample rows are in the JEE section of college_practice_db.sql |

## 1. Create a database, select it and create a table

**Source** · teachers_practice.sql

```sql
CREATE DATABASE teachers_practice;
USE teachers_practice;

CREATE TABLE teachers (
    teacher_id INT PRIMARY KEY,
    name VARCHAR(100),
    subject VARCHAR(100)
);

INSERT INTO teachers (teacher_id, name, subject)
VALUES (1, 'Arun', 'Python'), (2, 'manju', 'SQL'), (3, 'yesu', 'java');
```

- `CREATE DATABASE` creates the database. `USE` selects it for subsequent queries.
- `INT` stores whole numbers. `VARCHAR(100)` stores variable-length text up to 100 characters. `CHAR(2)` suits fixed-length country codes such as `IN`. `DECIMAL(10,2)` stores up to 10 digits total, with 2 after the decimal point.
- **Interview question** · What happens if you insert the same teacher ID twice? The primary key rejects the duplicate.

## 2. SELECT, WHERE and operators

**Sources** · teachers_practice.sql and college_practice_db.sql

```sql
USE college_practice_db;

SELECT name, course
FROM students
WHERE age >= 24 AND course IN ('Python', 'SQL');

SELECT name, age, age + 2 AS updated_age
FROM students;
```

| Pattern | Meaning | Example |
|---|---|---|
| `SELECT *` | Return every column | `SELECT * FROM students;` |
| `=`, `!=`, `>=`, `<=` | Compare values | `WHERE marks >= 80` |
| `AND`, `OR`, `NOT` | Combine or negate conditions | `WHERE (course = 'Python' OR course = 'SQL') AND marks >= 70` |
| `BETWEEN` | Include both endpoints | `WHERE marks BETWEEN 70 AND 90` |
| `IN` | Match any listed value | `WHERE course IN ('Python', 'SQL')` |
| `LIKE` | Match a text pattern | `WHERE name LIKE 'A%'` |
| `IS NULL` / `IS NOT NULL` | Test for missing or present values | `WHERE City IS NULL` |
| `AS` | Give an output column or table an alias | `age + 2 AS updated_age` |

**Interview question** · Does `age + 2 AS updated_age` save a new age? It only calculates a value in the query result. Use `UPDATE` to save a change.

## 3. LIKE, DISTINCT, ORDER BY and LIMIT

**Sources** · teachers_practice.sql, college_practice_db.sql and employee_db.sql

| Pattern | Meaning |
|---|---|
| `LIKE 'm%'` | Starts with m |
| `LIKE '%u'` | Ends with u |
| `LIKE 'm%u'` | Starts with m and ends with u |
| `LIKE 'A_un'` | The underscore matches exactly one character |
| `SELECT DISTINCT age, course` | Return each age-and-course combination once |
| `ORDER BY salary DESC, id ASC` | Highest salary first, with ties sorted by ID |
| `LIMIT 5` | Return at most five rows |

Case sensitivity for text comparisons depends on the column's collation. Pair `LIMIT` with `ORDER BY` when the question asks for a specific top or bottom result.

```sql
USE employee_db;

SELECT id, name, salary
FROM employees
ORDER BY salary DESC, id ASC
LIMIT 5;
```

**Interview question** · Who appears first in the sample employee data? Prakash, with a salary of 75,000.

## 4. ALTER, UPDATE, DELETE, TRUNCATE and DROP

**Sources** · college_practice_db.sql and teachers_practice.sql

```sql
USE college_practice_db;

-- The script already adds City. This is the pattern for a fresh table.
-- ALTER TABLE students ADD COLUMN City VARCHAR(50);

-- Check the row before updating.
SELECT student_id, name, City
FROM students
WHERE student_id = 6;

UPDATE students
SET City = 'Coimbatore'
WHERE student_id = 6;
```

| Command | What it does |
|---|---|
| `ALTER TABLE` | Changes the table structure |
| `UPDATE` | Changes values in existing rows |
| `DELETE FROM teachers WHERE teacher_id = 1` | Removes the matching row |
| `TRUNCATE TABLE teachers` | Removes all rows and keeps the table |
| `DROP TABLE teachers` | Removes the table and its data |

**Interview question** · What happens without `WHERE`? An `UPDATE` or `DELETE` targets all rows. An ID that has no matching row gives zero matches.

## 5. Aggregates, NULL and GROUP BY

**Sources** · college_practice_db.sql and employee_db.sql

| Function | What to remember |
|---|---|
| `COUNT(*)` | Counts rows |
| `COUNT(marks)` | Counts rows with a non-NULL marks value |
| `SUM(marks)` | Adds non-NULL marks |
| `AVG(marks)` | Averages non-NULL marks |
| `MIN(marks)`, `MAX(marks)` | Return the lowest and highest non-NULL values |

For marks `80, NULL, 100`, `COUNT(*)` gives 3, `COUNT(marks)` gives 2 and `AVG(marks)` gives 90. NULL also differs from an empty string or zero.

```sql
USE college_practice_db;

SELECT course, SUM(marks) AS total_marks, AVG(marks) AS average_marks
FROM students
GROUP BY course;
```

**Interview question** · What is wrong with `SELECT marks, SUM(course) FROM students GROUP BY age;`? The intended grouping is by `age`, so select `age`. The values to total are numeric marks, so use `SUM(marks)`. The corrected query is `SELECT age, SUM(marks) AS total_marks FROM students GROUP BY age;`.

## 6. WHERE vs HAVING

**Source** · employee_db.sql

```sql
USE employee_db;

SELECT department, COUNT(*) AS employee_count
FROM employees
WHERE salary >= 40000
GROUP BY department
HAVING COUNT(*) > 1
ORDER BY department;
```

1. `WHERE` keeps individual employees with salary at least 40,000.
2. `GROUP BY` groups those employees by department.
3. `HAVING` keeps departments with more than one qualifying employee.

**Expected result** · Finance has 3 and IT has 3.

**Interview question** · Which departments have a total salary above 80,000? Group by department and use `HAVING SUM(salary) > 80000`. The sample returns IT at 200,000 and Finance at 145,000. Sales totals exactly 80,000, so it is excluded.

## 7. Keys and constraints

**Sources** · student_marks_joins.sql and employees.department.sql

| Rule | Example from your files | What to remember |
|---|---|---|
| `PRIMARY KEY` | `students_1.student_id` | Uniquely identifies a row and disallows NULL |
| `NOT NULL` | `students_1.name` | Requires a non-NULL value |
| `UNIQUE` | `users.email` | Rejects repeated non-NULL emails. MySQL allows multiple NULLs in a nullable unique column |
| `CHECK` | `exam_results.marks BETWEEN 0 AND 100` | Restricts valid values. Add `NOT NULL` if marks must also be present |
| `DEFAULT` | `students_1.city` | Uses the declared value when city is omitted |
| `FOREIGN KEY` | `employees.department_id` references `departments.department_id` in the HR database | A non-NULL department ID must exist in the parent table |

**Interview questions**

- Can one primary key use two columns? Yes. A composite primary key makes the combination unique.
- Does inserting `''` into city use the default? The empty string is the supplied value. Omitting city uses the default.
- Why can Arun have no department in the HR table? His `department_id` is NULL and the column permits it.

## 8. INNER JOIN, LEFT JOIN and RIGHT JOIN

**Sources** · student_marks_joins.sql, employees.department.sql and HR_Multi_Table_Joins.sql

```sql
USE college_db_new;

SELECT s.student_name, m.mark
FROM students_db AS s
INNER JOIN marks AS m ON s.student_id = m.student_id
WHERE m.subject = 'SQL';
```

With both sample inserts loaded, this gives 20 rows. The two columns can be joined even without a declared foreign key on `marks.student_id`.

| Join in the HR database | What it keeps | Sample result |
|---|---|---|
| Employees INNER JOIN departments | Matching employee–department pairs | 7 rows |
| Employees LEFT JOIN departments | Every employee | 8 rows, including Arun with a NULL department |
| Employees RIGHT JOIN departments | Every department | 8 rows, including Marketing with a NULL employee |

```sql
USE hr_joins_practice_v2;

SELECT d.department_name, COUNT(e.employee_id) AS employee_count
FROM departments AS d
LEFT JOIN employees AS e ON d.department_id = e.department_id
GROUP BY d.department_id, d.department_name
ORDER BY d.department_id;
```

**Interview question** · Why use `COUNT(e.employee_id)` here? For Marketing, the LEFT JOIN produces one row with a NULL employee ID. `COUNT(e.employee_id)` gives 0 and `COUNT(*)` gives 1. To find only empty departments, use `WHERE e.employee_id IS NULL` on the LEFT JOIN without grouping.

## 9. Three-table and five-table joins

**Source** · HR_Multi_Table_Joins.sql

| Join path | Matching column |
|---|---|
| Employees → departments | `department_id` |
| Departments → locations | `location_id` |
| Locations → countries | `country_id` |
| Countries → regions | `region_id` |

```sql
USE hr_joins_practice_v2;

SELECT e.first_name, d.department_name, l.city, r.region_name
FROM employees AS e
INNER JOIN departments AS d ON e.department_id = d.department_id
INNER JOIN locations AS l ON d.location_id = l.location_id
INNER JOIN countries AS c ON l.country_id = c.country_id
INNER JOIN regions AS r ON c.region_id = r.region_id;
```

Stop after locations for the three-table example. Chain LEFT JOINs to preserve all employees. In the source's chained RIGHT JOIN example, each join preserves its current right-side table, and the last join preserves every region.

**Interview question** · Where does the region ID come from? `countries.region_id` connects to `regions.region_id`. Employees and departments reach it through the intervening tables.

## 10. FULL OUTER JOIN and UNION ALL

**Source** · HR_Multi_Table_Joins.sql

In MySQL, build the full employee–department result by combining an employee-side LEFT JOIN with only the unmatched departments. The source extends both branches with city and region.

```sql
USE hr_joins_practice_v2;

SELECT e.first_name, d.department_name
FROM employees AS e
LEFT JOIN departments AS d ON e.department_id = d.department_id

UNION ALL

SELECT e.first_name, d.department_name
FROM departments AS d
LEFT JOIN employees AS e ON d.department_id = e.department_id
WHERE e.employee_id IS NULL;
```

**Expected result** · 9 rows, including Arun and Marketing. `UNION ALL` keeps duplicate output rows. `UNION` removes duplicates across the selected columns. The second branch's NULL filter prevents adding the matched rows again.

## 11. Views

**Sources** · jee_employees.sql and college_practice_db.sql

```sql
USE jee_employees;

CREATE OR REPLACE VIEW jee_it_employees AS
SELECT emp_id, name, salary
FROM jee_1
WHERE department = 'IT';

SELECT * FROM jee_it_employees;
```

- A view gives a name to a query so you can read it like a table.
- `employee_names` shows a subset of columns. `jee_it_employees` also filters rows.
- `SHOW TABLES` includes views. `DROP VIEW view_name` removes the view definition and leaves the base table intact.
- After loading the JEE sample data, the IT view returns Arun, Ravi and Sneha.

**Interview question** · If a new IT employee is inserted into `jee_1`, will they appear in the view? Yes, if the row matches the view query.

## 12. Extra interview practise using your tables

These examples extend the topics in your files.

```sql
USE employee_db;

-- Employees earning above the company average.
SELECT name, salary
FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);

-- Second-highest distinct salary. Returns NULL if no second salary exists.
SELECT MAX(salary) AS second_highest_salary
FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);
```

The inner SELECT is a **subquery**. The second-highest distinct salary in `employee_db` is 60,000.

```sql
USE jee_employees;

-- Find repeated email values in a table without an email UNIQUE rule.
SELECT email, COUNT(*) AS occurrences
FROM jee_1
WHERE email IS NOT NULL
GROUP BY email
HAVING COUNT(*) > 1;
```

The supplied JEE rows produce zero duplicate emails. To practise ties, rank the same JEE salaries mentally. Both 55,000 salaries have `DENSE_RANK() = 4` and `RANK() = 4` when ranked by descending salary. The next salary has dense rank 5 and rank 6. `ROW_NUMBER()` assigns different row numbers even when salaries tie. A CTE is a named result defined with `WITH` for one statement.

## Setup fixes before running the source scripts

| File | What to check |
|---|---|
| employees.department.sql → HR_Multi_Table_Joins.sql | Run the schema and inserts first, then the join queries. The HR `employees` table uses `employee_id` and `first_name`. The separate `employee_db.employees` table uses `id`, `name` and `salary`. |
| jee_employees.sql | Add `USE jee_employees;` after creating the database. The view named `it_employees` filters for HR in the original. Use `jee_it_employees` for the IT example. |
| college_practice_db.sql | Run its JEE section after creating `jee_employees.jee_1`. Use `jee_1` consistently, since table-name case can matter. Switch back with `USE college_practice_db;` before the final `SELECT * FROM students;`. The supplied student inserts start at ID 4, so operations on IDs 1–3 affect zero rows on a fresh load. |
| college_practice_db.sql | Rename the alias on `COUNT(course)` to `courses_present` and the alias on `MAX(marks)` to `maximum_marks` so the labels match the calculations. |
| student_marks_joins.sql | Finish the `students_1` insert for Kavya with a semicolon instead of the trailing comma. Duplicate ID and email examples are expected to fail after the original rows are inserted. Run them individually. The foreign-key demo at the end needs a `departments(dept_id)` parent table in `college_db_new`. |
| teachers_practice.sql | The script deletes teacher ID 1. Check that row before running DELETE if you are practising lookups. |

Use single quotes for text literals throughout.

## Quick mock interview

1. Explain WHERE vs HAVING, then write a query that uses both.
2. List all departments and employee counts, including departments with zero employees.
3. Join students to marks and return SQL marks of at least 80.
4. Explain COUNT(*) vs COUNT(column) with a NULL example.
5. Write the five-table HR join from memory.
6. Find the second-highest distinct salary and explain how ties are handled.
7. Explain PRIMARY KEY, UNIQUE and FOREIGN KEY using your tables.
8. Create a view showing only IT employees and explain what happens after a new IT employee is inserted.
