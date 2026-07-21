import csv 

# with open("emp1.csv","x",newline="") as f:
#     write=csv.writer(f)

#     write.writerow(["name","id","city"])
#     write.writerow(["karthika","1","chennai"])
#     write.writerow(["pari","11","chennai"])
# with open("emp.csv", "r") as f:
#     reader = csv.reader(f)

#     for row in reader:
#         print(row)

# import csv

# with open("emp.csv", "r") as f:
#     reader = csv.reader(f)

#     next(reader)

#     for row in reader:
#         print("Name:", row[0])
#         print("id:", row[1])
#         print("city:", row[2])
#         print("-----")







import csv

rows = [
    ["Name", "Age", "Course"],
    ["John", 21, "Python"],
    ["Alice", 22, "Java"],
    ["Bob", 20, "AI"],
    ["David", 23, "C++"]
]

with open("emp2.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(rows)




