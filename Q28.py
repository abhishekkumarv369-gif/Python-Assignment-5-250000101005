# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

ch = input("Enter a character: ").lower()
if len(ch) == 1 and ch in "aeiou":
    print("Vowel")
elif len(ch) == 1 and ch.isalpha():
    print("Consonant")
else:
    print("Please enter one alphabet")
