#Biggest of three numbers
a=float(input("enter 1 num:"))
b=float(input("enter 2 num:"))
c=float(input("enter 3 num:"))
if a>=b and a>=c:
    largest=a
elif b>=a and b>=c:
    largest=b
else:
    largest=c
    print("the largest number",largest)
