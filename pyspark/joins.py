from pyspark.sql import SparkSession

# 1. Create SparkSession
spark = SparkSession.builder \
    .appName("InnerJoinExample") \
    .master("local[*]") \
    .getOrCreate()
# # 2. Employee data
# employees = [
#     (1, "Arun", 101),
#     (2, "Priya", 102),
#     (3, "Kumar", 103),
#     (4, "Divya", 104)
# ]

# emp_df = spark.createDataFrame(
#     employees,
#     ["emp_id", "name", "dept_id"]
# )


# # 3. Department data
# departments = [
#     (101, "IT"),
#     (102, "HR"),
#     (103, "Finance"),
#     (105, "Sales")
# ]

# dept_df = spark.createDataFrame(
#     departments,
#     ["dept_id", "department"]
# )

# dept_df = spark.createDataFrame(
#     departments,
#     ["dept_id", "department"]
# )


# # 4. Display Employee DataFrame
# print("EMPLOYEE DATA")
# emp_df.show()
# print("DEPARTMENT DATA")
# dept_df.show() 

# res=emp_df.join(dept_df,"dept_id","inner") 
# left=emp_df.join(dept_df,"dept_id","left") 
# right=emp_df.join(dept_df,"dept_id","right") 
# full = emp_df.join(
#     dept_df,
#     "dept_id",
#     "full"
# )
# left_semi = emp_df.join(
#     dept_df,
#     "dept_id",
#     "left_semi"
# )
# left_anti1 = emp_df.join(
#     dept_df,
#     "dept_id",
#     "left_anti"
# )
# cross=emp_df.crossJoin(dept_df)
# print("INNER JOIN RESULT")
# res.show()
# print("left JOIN RESULT")
# left.show()
# print("Right JOIN RESULT")
# right.show()
# print("Full-join JOIN RESULT")
# full.show()
# print("left-semi JOIN RESULT")
# left_semi.show()
# print("left-anti JOIN RESULT")
# left_anti1.show()
# print("cross JOIN RESULT")
# cross.show()
students = [
    (1, "Python", "Arun"),
    (1, "Java", "Arun"),
    (2, "Python", "Priya"),
    (2, "Java", "Priya")
]

student_df = spark.createDataFrame(
    students,
    ["student_id", "subject", "name"]
)


# Marks data
marks = [
    (1, "Python", 85),
    (1, "Java", 90),
    (2, "Python", 78),
    (2, "Java", 88)
]

marks_df = spark.createDataFrame(
    marks,
    ["student_id", "subject", "marks"]
)

res=student_df.join(marks_df,["student_id","subject"],"inner")
result = student_df.join(
    marks_df,
    (student_df.student_id == marks_df.student_id) &
    (student_df.subject == marks_df.subject),
    "inner"
)


# result = emp_df.join(
#     broadcast(dept_df),
#     "dept_id",
#     "inner"
# )






res.show()
result.show()
spark.stop()
