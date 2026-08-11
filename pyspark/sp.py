from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("SalesApp") \
    .getOrCreate()

df = spark.read.csv(
    "sales.csv",
    header=True,
    inferSchema=True
)

df.show()