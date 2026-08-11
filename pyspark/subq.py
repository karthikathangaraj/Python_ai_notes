from pyspark.sql import SparkSession 
spark = SparkSession.builder \
    .appName("SparkSQLAdvanced") \
    .master("local[*]") \
    .getOrCreate()
data = [
    (1, "Arun", "IT", 50000),
    (2, "Priya", "HR", 60000),
    (3, "Kumar", "IT", 70000),
    (4, "Divya", "Sales", 55000),
    (5, "Ravi", "HR", 65000),
    (6, "Meena", "IT", 80000)
]

columns = [
    "id",
    "name",
    "department",
    "salary"
]

df = spark.createDataFrame(
    data,
    columns
) 
df.createOrReplaceTempView("employees") 

print("Employees above average salary") 

print("Employees above average salary")

result1 = spark.sql("""
    SELECT *
    FROM employees
    WHERE salary > (
        SELECT AVG(salary)
        FROM employees
    )
""")

result1.show() 


result2 = spark.sql("""
    SELECT *
    FROM employees
    WHERE department IN (
        SELECT department
        FROM employees
        GROUP BY department
        HAVING COUNT(*) >= 2
    )
""") 
result2.show() 

print("Department average salary") 

result3 = spark.sql("""
    WITH high_salary AS (
        SELECT *
        FROM employees
        WHERE salary > 60000
    )

    SELECT *
    FROM high_salary
""")

result3.show()
print("Departments with average salary > 60000")

result5 = spark.sql("""
    WITH department_salary AS (

        SELECT
            department,
            AVG(salary) AS avg_salary
        FROM employees
        GROUP BY department

    ),

    high_departments AS (

        SELECT *
        FROM department_salary
        WHERE avg_salary > 60000

    )

    SELECT *
    FROM high_departments
""")

result5.show() 
spark.stop()