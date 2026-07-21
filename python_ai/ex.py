from openpyxl import Workbook

wb = Workbook()
sheet = wb.active

sheet["A1"] = "Name"
sheet["B1"] = "Age"

sheet.append(["John", 25])
sheet.append(["Alice", 22])

wb.save("students.xlsx")