# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

text = input("Enter a string: ").lower()
vowels = 0
consonants = 0
for ch in text:
    if ch.isalpha():
        if ch in "aeiou":
            vowels += 1
        else:
            consonants += 1
print("Vowels =", vowels)
print("Consonants =", consonants)
