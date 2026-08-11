from pyspark.sql import SparkSession 
spark = SparkSession.builder \
    .appName("ORCExample") \
    .master("local[*]") \
    .getOrCreate() 
data = [
    (1, "Arun", "IT", 50000),
    (2, "Priya", "HR", 60000),
    (3, "Kumar", "IT", 70000)
]

df = spark.createDataFrame(
    data,
    ["id", "name", "department", "salary"]
) 

df.write \
    .mode("overwrite") \
    .orc("output/employees_orc")
orc_df = spark.read.orc(
    "output/employees_orc"
)

orc_df.show() 
orc_df.printSchema() 
spark.stop()