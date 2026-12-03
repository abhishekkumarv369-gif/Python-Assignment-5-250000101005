# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

def reverse_string(text):
    result = ""
    for ch in text:
        result = ch + result
    return result

print(reverse_string(input("Enter a string: ")))
