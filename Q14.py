# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

text = input("Enter text to save: ")
file = open("user_text.txt", "w")
file.write(text)
file.close()
print("Data saved")
