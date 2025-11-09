n=int(input("Enter the n valve:"))
count=0
for i in range(2,n):
 if n%i==0:
        count=count+1
        break
if count==0:
    print("Prime number")
else:
        print("Not a prime number")

#2.Write a Program to display all prime numbers within an interval 
start=int(input("Enter the start of the interval:"))
end=int(input("Enter the end of the interval:"))
print("Prime numbers between",start,"and",end,"are:")
for num in range(start,end+1):
    if num>1:
        for i in range(2,num):
            if num%i==0:
                break
        else:
            print(num)
