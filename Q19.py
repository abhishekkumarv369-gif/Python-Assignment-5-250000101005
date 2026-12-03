# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

n = int(input("Enter a number: "))
file = open("table.txt", "w")
for i in range(1, 11):
    file.write(str(n) + " x " + str(i) + " = " + str(n * i) + "\n")
file.close()
print("Table saved")
