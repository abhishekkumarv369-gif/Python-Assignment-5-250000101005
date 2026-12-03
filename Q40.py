# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))
for n in range(start, end + 1):
    prime = True
    if n < 2:
        prime = False
    for i in range(2, n):
        if n % i == 0:
            prime = False
            break
    if prime:
        print(n, end=" ")
print()
