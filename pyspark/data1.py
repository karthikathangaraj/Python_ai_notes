from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("DataFrameExample") \
    .master("local[*]") \
    .getOrCreate()

# data = [
#     (1, "Arun", 25),
#     (2, "Priya", 28),
#     (3, "Ravi", 24)
# ]
# df = spark.createDataFrame(data) 
from pyspark.sql.types import (
    StructType,
    StructField,
    IntegerType,
    StringType
)
schema = StructType([
    StructField("id", IntegerType(), True),
    StructField("name", StringType(), True),
    StructField("age", IntegerType(), True)
])
rdd = spark.sparkContext.parallelize([
    (1, "Arun", 25),
    (2, "Priya", 28),
    (3, "Ravi", 24)
])


df1=spark.read.csv(
    "sales.csv",
    header=True,
    inferSchema=True
)
df2=spark.read.json("j1.json")
df = spark.createDataFrame(
    rdd,schema,
    ["id", "name", "age"]
)
df.show()
df.printSchema() 

df1.show() 