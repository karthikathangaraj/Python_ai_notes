from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("RepartitionDemo") \
    .master("local[1]") \
    .getOrCreate()

sc = spark.sparkContext

# Create RDD with 2 partitions
rdd = sc.parallelize(
    [1, 2, 3, 4, 5, 6, 7, 8],
    2
)

print("Before repartition:")
print("Number of partitions:", rdd.getNumPartitions())
print("Data:", rdd.glom().collect())

# Change to 4 partitions
new_rdd = rdd.repartition(4)

print("\nAfter repartition:")
print("Number of partitions:", new_rdd.getNumPartitions())
print("Data:", new_rdd.glom().collect())

spark.stop()