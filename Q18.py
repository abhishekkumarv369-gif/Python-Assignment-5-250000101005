# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

name = input("Enter name: ")
roll = input("Enter roll number: ")
marks = input("Enter marks: ")
file = open("student_details.txt", "w")
file.write("Name: " + name + "\n")
file.write("Roll Number: " + roll + "\n")
file.write("Marks: " + marks + "\n")
file.close()
