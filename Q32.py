# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

def add_numbers(*args):
    total = 0
    for n in args:
        total += n
    return total

print(add_numbers(10, 20, 30, 40))
