# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

def palindrome(text):
    return text == text[::-1]

word = input("Enter a string: ")
if palindrome(word):
    print("Palindrome")
else:
    print("Not palindrome")
