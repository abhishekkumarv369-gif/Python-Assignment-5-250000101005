# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

values = (10, 20, 30)
print("Original tuple:", values)
# Tuples cannot be changed directly.
new_values = values[:1] + (99,) + values[2:]
print("Modified tuple:", new_values)
