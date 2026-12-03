# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

# Write mode replaces old content.
file = open("mode_demo.txt", "w")
file.write("First content")
file.close()

# Append mode adds content at the end.
file = open("mode_demo.txt", "a")
file.write("\nAdditional content")
file.close()

file = open("mode_demo.txt", "r")
print(file.read())
file.close()
