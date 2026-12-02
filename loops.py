a=int(input("enter the number:"))
b=int(input("enter the number:"))
c=int(input("enter the number:"))
if a>b and a>c:
    print("a is greater")
elif b>c and b>a:
    print("b is greater")
else:
    print("c is greater")




# bitwise 
a=5
b=4
res1=(a | b)
res2=(a & b)

# swap of two numbers
a=int(input("enter the number:")) 
b=int(input("enter the number:"))
a,b = b,a
print("a",a)
print("b",b)


# sum of digit
num=456
sum=0
while num>0:
    last=num%10
    sum=sum +last
    num=num//10
print("sum of digit:",sum)

height=10
radius=2
pi=3.14

volume=pi*radius*radius*height
print(volume)

product=1
sum=0
result=0
for i in range (1,5):
    sum=sum + product
    result=result+sum
    product=product*10
    print(sum)


sum=0
result=0
n=4
for i in range(1,n+1):
    sum = sum*10 + n
    result=result+sum
    print(result)


nums = [10,20,30,40]

print(nums)
print(nums[0])
print(nums[1])
print(nums[2])
print(nums[3])
