'''
NAME : PARV JAIN
ENROLLMENT NO. : 0176CD231103
BRANCH: CSE-DS
BATCH : 5
BATCH TIME : 10:30 AM
'''

'''
Basic if else problem :


Q.1 Write a program to check whether a number is positive , negative , zero.
SOLUTION:
num=int(input("enter a number : "))
if num > 0:
    print("positive")
if num == 0:
    print("zero")
else:
    print("negative")



Q.2 Write a program to check whether a number is even or odd. 
SOLUTION:
num= int(input("enter a number : "))
if num%2==0:
    print("number is even")
else:
    print("number is odd")



Q.3 Write a program a year is leap year or not.
SOLUTION:
year = int(input("enter year : "))

if (year%4 == 0 and year%100 != 0)or (year%400 == 0):
    print(f"{year} is leap year")
else:
    print(f"{year} is a not a leap year")



Q.4 Write a program to find the greatest of two numbers.
SOLUTION:
num1=int(input("enter first number : "))
num2=int(input("enter second number : "))
if num1 > num2:
    print(f"{num1} is greatest")
else:
    print(f"{num2} is gratest")


    
Q.5 Write a program to check whether a person is eligible to vote (age>=18)
SOLUTION:
age=int(input("enter your age : "))
if age >=18:
        print(f"your age is : {age} \nyou are eligible to vote")
else:
    print(f"your age is : {age} \nyou are not eligible to vote")



Q.6 Write a program to check whether a given chracter is vowel or consonants.
SOLUTION:
char=input("enter a charcter : ")
if char =='a' or char =='e' or char=='i' or char=='o' or char=='u' or char=='A' or char=='E' or char=='I' or char=='O' or char=='U' :
    print(f"{char} is a vowel")
else:
    print(f"{char} is not a vowel")


    
Q.7 Write a program to check if number is divisible by 5.
SOLUTION:
num=int(input("enter a number : "))
if num%5==0:
    print(f'{num} is divisible by 5')
else:
    print(f'{num} is not divisible by 5')



Q.8 Write a program to determine whether a number is a singlr digit ,two digit ,or
more than two digit number.
SOLUTION:
num=int(input("enter a positive number : "))
if 0<=num<10:
    print(f"{num} is single digit number")
elif 10<=num<100:
    print(f"{num} number is two digit number")
else:
    print(f"{num} number is more than two digit number")


    
Q.9 Write a program to check wheather a student is passed or failed(passing marks =40

marks=int(input("enter the marks of student : "))
if marks>=40:
    print("you passed the exam")
else:
    print("failed")



Q.10 Write a program to find whether the enterred number is a multiple of both 3 and 7.
SOLUTION:
num=int(input("enter a number : "))
if num%3==0 and num%7==0:
    print(f'{num} is divisible')
else:
    print(f'{num} is not divisible')

Ladder if & Nested if:



Q.1 Write a program to find greatest amony three numbers.
SOLUTION:
num1=int(input("enter first number : "))
num2=int(input("enter second number : "))
num3=int(input("enter third number : "))
if num1>num2 and num1>num3:
    print(f'{num1} is greater than {num2} and {num3}')
elif num2>num1 and num2>num3:
    print(f'{num2} is greater than {num1} and {num3}')
else:
    print(f'{num3} is grater than {num1} and {num2}')


    
Q.2 Write a program to classify person based on age : Child(<13), Teenager(13-19),Adult(20-59)
Senior(60+).
SOLUTION:
age=int(input("enter your age : "))
if age<13:
    print("you are child")
elif 13<age<=19:
    print("you are Teenager")
elif 20<=age<=59:
    print("you are adult")
else:
    print("you are Senior")



Q.3 Write a program to assign grades based marks:
SOLUTION:
mar=int(input(" enter your marks : "))
if 90<=mar<=100:
    print("you got A grade")
elif 89<=mar<=75:
    print("you got B grade")
elif 50<=mar<=74:
    print(" you got C grade")
elif 35<= mar <=49:
    print("you got D grade ")
else:
    print("you Fail")


Q.4 Write a program to check the type of triange(equilateral,isosceles, or scalene) based on sides.
SOLUTION:
side1=int(input("enter the first side of triangle : "))
side2=int(input("enter the second side of triangle : "))
side3=int(input("enter the third side of triangle : "))
if side1==side2==side3:
    print("equilateral triangle")
elif side1==side2 or side2==side3 or side3==side1:
    print("isoceles triangle")
else:
    print("scelene triangle")



Q.5 Write a program to check if a character is uppercase, lowercase, digit, or special symbol.
4
SOLUTION:
char=input(("enter a string : "))
if char.isupper():
    print("string is uppercase")
elif char.islower():
    print("string is lowercase")
elif char.isdigit():
    print("string is digit")
else :
    print("string is special symbol")



Q.6 Write a program to calculate electricity bill based on units:
Up to 100 units: ₹5 per unit,
101–200 units: ₹7 per unit,
Above 200 units: ₹10 per unit.
SOLUTION:
unit=int(input("enter unit : "))
if unit <=100:
    print(f"your electricity bill for {unit} unit is {unit*5} rupees")
elif 101<=unit<+200:
    print(f"your electricity bill for {unit} unit is {unit*7} rupees")
else:
    print(f"your electricity bill for {unit} unit is {unit*10} rupees")



Q.7 Write a program to determine the largest of four numbers using nested if.
SOLUTION:
num1=int(input("enter first number : "))
num2=int(input("enter second number : "))
num3=int(input("enter third number : "))
num4=int(input("enter fourth number : "))
if num1>num2:
    if num1>num3:
        if num1>num4:
            print(f'{num1} is greatest')
        else:
            print(f'{num4} is greatest')
    else:
        if num3>num4:
            print(f'{num3} is gratest')
        else:
            print(f'{num4} is greatest')
else:
    if num2>num3:
        if num2>num4:
            print(f'{num2} is graetest')
        else:
            print(f'{num4} is greatest')
    else:
        if num3>num4:
            print(f'{num3} is greatest')
        else:
            print(f'{num4} is greatest')



Q.8 Write a program to check if a given year is a century year and also a leap year.
SOLUTION:
year=int(input("enter the year : "))
if year%100==0:
    if (year%4==0 and year%100!=0)or(year%400==0):
        print(f"{year} year is a century year or leap year")
    else:
        print(f"{year} year is century year")
else:
    if year%100==0:
        print(f"{year} year is century year")
    else:
        print(f"{year} year is leap year")



Q.9 Write a program to classify BMI value: Underweight (<18.5), Normal (18.5-24.9), Overweight (25-29.9),
Obese (30+).
SOLUTION:
bmi=float(input('enter your bmi : '))
if bmi<18.5:
    print("you are underweight")
elif 18.5<bmi<=24.9:
    print("your weight is normal")
elif 25<=bmi<=29.9:
    print("you are overweight")
else:
    print("obese your weight is above 30")




Q.10 Write a program to display the smallest number among three using nested if.
SOLUTION:
num1=int(input("enter first number : "))
num2=int(input("enter second number : "))
num3=int(input("enter third number : "))
if num1<num2:
    if num1<num3:
        print(f'{num1} is smallest ')
    else:
        print(f'{num3} is smallest')
else:
    if num2<num3:
        print(f'{num2} is smallest')
    else:
        print(f'{num3} is smallest')

For Loop



Q.1 Write a program using a for loop to print all Armstrong numbers between 100 and 999. (Armstrong number:
sum of cubes of digits equals the number itself. Example: 153 => 1³+5³+3³ = 153).
SOLUTION:
num=int(input("enter a number : "))
pow=len(str(num))
sum=0
for digit in str(num):
    sum=sum+int(digit)**pow
if sum==num:
    print(f"{num} is an Armstrong number")
else:
    print(f"{num} is not Armstrong number")




Q.2 Write a program to generate and display the first n prime numbers using a for loop.
SOLUTION:
num=int(input("enter how many prime number you want : "))
prime=[]
for prime_num in range (2,num*20):
    for i in range(2,prime_num):
        if prime_num%i==0:
            break
    else:
        prime.append(prime_num)
        if len(prime) == num:
            break
print(*prime)




Q.3 Write a program to display all numbers from 1 to 500 that are divisible by 3,
but the sum of their digits should not exceed 10.
SOLUTION:
for num in range (1,501):
    if num%3==0:
        sum=0
        for digit in str(num):
            sum+=int(digit)
        if sum<=10:
            print(num)




Q.4 Write a program using a for loop to print a pyramid of stars (*) of height n.
Example for n=4:
   *
  ***
 *****
*******

SOLUTION:
n=5
for i in range (1, n+1):
    print(" " *(n-i)+ "*"*(2*i-1))




Q.5 Write a program to accept a string and check whether it is a pangram (contains all 26 alphabets at least once)
using a for loop.
SOLUTION:
sen=str(input("enter a sentence"))
alphabet="qwertyuiopasdfghjklzxcvbnm"
count=0
for char in alphabet:
    if char in sen:
        count+=1
if count==26:
    print("sentence is a pangram")
else:
    print("sentence is not a pangram")




Q.6 Write a program using a for loop to print all twin primes between 1 and 100. (Twin primes: pairs of prime
numbers with a difference of 2, e.g., (3,5), (11,13)).
SOLUTION:
for i in range(2,100):
    for j in range (2,i):
        if i%j==0:
            break
    else:
        for k in range (2,i+2):
            if (i+2)%k==0:
                break
        else:
            print(f'{i},{i+2}')






Q.7 Write a program that accepts a number from the user and prints whether it is a Harshad number (number
divisible by the sum of its digits) using a for loop.
SOLUTION:
num=int(input("enter a number"))
sum=0
for digit in str(num):
    sum+=int(digit)
if num%sum==0:
    print(f'{num} is harshad number')
else:
    print(f'{num} is not harshad number')




Q.8 Write a program to generate Pascal’s Triangle up to n rows using a for loop.
SOLUTION:
n=int(input("enter value of n : "))
for i in range (n):
    print(" "*(n-i-1),end=" " )
    num=1
    for j in range(i+1):
        print(num,end=" ")
        num=num*(i-j)//(j+1)
    print()





Q.9 Write a program using a for loop to display the sum of the series:
1² + 2² + 3² + ... + n²
SOLUTION:
num=int(input("enter the n values"))
sum_sq=0
for i in range (1,num+1):
    sum_sq+=i**2
    if i<num:
        print(f'{i}^2',end='+')
    else:
        print(f'{i}^2',end='=')
print(sum_sq)




Q.10 Write a program that accepts a number from the user and prints whether it is a Strong number (sum of
factorials of digits = number itself) using a for loop. Example: 145 => 1! + 4! + 5! = 145.
SOLUTION:
'''
num=int(input("enter a number you want a factorial"))
ori_num=int(num)
fact_sum=0
for digit in str(num):
    fact=1
    for i in range(1, int(digit)+1):
        fact*=i
    fact_sum+=fact
if fact_sum == ori_num:
    print(f'{num} is a strong number')
else:
    print(f'{num} is not a string number')
print(str(digit)+"!",end="+")

