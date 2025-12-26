def oneiterations(a,b):
    print(a*b)
def niterations(a,b):
    c=a
    for i in range(1,b):
        a+=c
    print(a)
a=int(input("Enter number 1:"))
b=int(input("Enter number 2:"))
oneiterations(a,b)
niterations(a,b)