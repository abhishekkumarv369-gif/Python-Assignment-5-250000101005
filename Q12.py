# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

names = ["Aman", "Riya", "Abhishek", "Neha", "Rohit"]
file = open("students.txt", "w")
for name in names:
    file.write(name + "\n")
file.close()
print("Names written to file")
