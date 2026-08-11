from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = SparkSession.builder \
    .appName("AggregationExample") \
    .master("local[*]") \
    .getOrCreate()

data = [
    (1, "Arun",   "IT",    50000),
    (2, "Priya",  "HR",    60000),
    (3, "Kumar",  "IT",    70000),
    (4, "Divya",  "HR",    55000),
    (5, "Ravi",   "IT",    80000),
    (6, "Priya",  "Sales", 65000)
]

df = spark.createDataFrame(
    data,
    ["id", "name", "department", "salary"]
)

df.show() 

# df.count() 
# df.select(sum("salary")).show() 
# df.select(avg("salary")).show()
# df.select(min("salary")).show() 
# df.select(max("salary")).show() 
# df.select(count("name")).show()
# df.select(count_distinct("name")).show()  
# df.groupBy("department").count().show() 
# df.agg(sum("salary")).show() 
# df.groupBy("department").agg(sum("salary")).show() 
# df.groupBy("department").agg(
#     count("*").alias("employee_count"),
#     sum("salary").alias("total_salary"),
#     avg("salary").alias("average_salary"),
#     min("salary").alias("minimum_salary"),
#     max("salary").alias("maximum_salary")).show()


df.agg(sum(when(col("salary") > 60000,1) .
           otherwise(0).alias("MAX-salary"))).show() 
df.groupBy("department").agg(
    sum(
        when(col("salary") > 60000, 1)
        .otherwise(0)
    ).alias("high_salary_count")
).show()