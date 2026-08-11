from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("CoalesceDemo") \
    .master("local[*]") \
    .getOrCreate()

sc = spark.sparkContext

# Create RDD with 4 partitions
rdd = sc.parallelize(
    [1, 2, 3, 4, 5, 6, 7, 8],
    4
)

print("Before coalesce:")
print("Number of partitions:", rdd.getNumPartitions())
print("Data:", rdd.glom().collect())

# Reduce to 2 partitions
new_rdd = rdd.coalesce(2)

print("\nAfter coalesce:")
print("Number of partitions:", new_rdd.getNumPartitions())
print("Data:", new_rdd.glom().collect())

spark.stop()