# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

import math
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
gcd = math.gcd(a, b)
if gcd != 0:
    lcm = abs(a * b) // gcd
else:
    lcm = 0
print("GCD =", gcd)
print("LCM =", lcm)
