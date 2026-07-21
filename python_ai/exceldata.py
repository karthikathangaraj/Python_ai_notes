from openpyxl import Workbook 
wb = Workbook()
ws = wb.active
ws.title = "Students"
ws["A1"] = "Name"
ws["B1"] = "Age"
ws["C1"] = "Course"

ws["A2"] = "John"
ws["B2"] = 21
ws["C2"] = "Python"

wb.save("studs.xlsx")