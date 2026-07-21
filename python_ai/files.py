# f=open("sample.txt","a+")

# f.write("new data added")
# f.write("\n java")
# f.seek(0)
# content=f.readlines(9)
# print(content)
# f.close()
with open("data.txt", "a") as f:
    data = f.read()

print(data)