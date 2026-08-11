from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("ParquetExample") \
    .master("local[*]") \
    .getOrCreate()

# Create data
data = [
    (1, "Arun", 25),
    (2, "Priya", 28),
    (3, "Karthik", 30)
]

# Create DataFrame
df = spark.createDataFrame(
    data,
    ["id", "name", "age"]
)

# Display DataFrame
df.show()

# Write DataFrame as Parquet
df.write.parquet("output/parquet_data")

spark.stop()
# df = spark.read \
#     .option("header", True) \
#     .option("inferSchema", True) \
#     .csv("output/employees_csv") 

# schema = StructType([
#     StructField("id", IntegerType(), True),
#     StructField("name", StringType(), True),
#     StructField("department", StringType(), True),
#     StructField("salary", IntegerType(), True)
# ])