# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("numbers.txt", "w")
for i in range(1, 101):
    file.write(str(i) + "\n")
file.close()
print("Numbers saved")
