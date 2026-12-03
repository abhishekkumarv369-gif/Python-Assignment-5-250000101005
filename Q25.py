# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

def string_length(text):
    count = 0
    for ch in text:
        count += 1
    return count

print("Length =", string_length(input("Enter a string: ")))
