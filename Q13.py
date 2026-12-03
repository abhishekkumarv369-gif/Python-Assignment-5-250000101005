# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

text = input("Enter a string: ")
ch = input("Enter one character: ")
if len(ch) == 1 and text.startswith(ch) and text.endswith(ch):
    print("String starts and ends with", ch)
else:
    print("Condition is not satisfied")
