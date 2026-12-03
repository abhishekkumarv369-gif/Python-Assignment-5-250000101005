# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

n = int(input("Enter a number: "))
prime = True
if n < 2:
    prime = False
for i in range(2, n):
    if n % i == 0:
        prime = False
        break
if prime:
    print("Prime number")
else:
    print("Not a prime number")
