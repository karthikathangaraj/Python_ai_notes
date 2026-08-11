from pyspark.sql import SparkSession
from pyspark.sql.functions import udf
from pyspark.sql.types import StringType 
spark = SparkSession.builder \
    .appName("PythonUDFExample") \
    .master("local[*]") \
    .getOrCreate()
data = [
    (1, "Arun", 50000),
    (2, "Priya", 60000),
    (3, "Kumar", 70000),
    (4, "Divya", 80000)
]

df = spark.createDataFrame(
    data,
    ["id", "name", "salary"]
)

df.show()

def salary_category(salary):

    if salary >= 70000:
        return "High"

    elif salary >= 60000:
        return "Medium"

    else:
        return "Low"
salary_udf=udf(
    salary_category,
    StringType()
) 
spark.udf.register(
    "salary_category",
    salary_category,
    StringType()
)
result=df.withColumn("category",salary_udf(df.salary)) 
result.show() 
spark.stop()