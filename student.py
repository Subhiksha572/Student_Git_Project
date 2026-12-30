# Student Details

name = input("Enter Student Name: ")
usn = input("Enter USN: ")

m1 = float(input("Enter Subject 1 Marks: "))
m2 = float(input("Enter Subject 2 Marks: "))
m3 = float(input("Enter Subject 3 Marks: "))

average = (m1 + m2 + m3) / 3

print("\nStudent Details")
print("Name:", name)
print("USN:", usn)
print("Average Marks:", average)