# que : write a function to check whether a number is positive,negative or zero.
num = int(input("enter the number : "))
def check() :
    if num > 0 :
        print ("positive")
    elif num < 0 :
        print("negative")
    else:
        print("zero")

check()       

#que : write a function to check whether number is even or odd.

number = int(input("enter the number : "))
def find() :
    if number % 2 == 0 :
        print("even")
    else :
        print("odd")

find()   

#que : write the function that accepts the 2 numbers and returns the greater number.


def greatest(a,b) :
    return a if a > b else b
print(greatest(10,200))


#que :write the function to check a person is eligible to vote.

age = int(input("entre your age :"))
def check_age() :
    if age >=18 :
        print("eligible to vote")
    else :
        print("not eligible to vote")
check_age()   

#que : write a function to check the number is divisible by 5.

n = int(input("enter the number : "))
def checking() :
 if n % 5 == 0 :
    print("divisible by 5")
 else :
    print("not divisible by 5")

checking() 

#que :write the program to check whether given number is leap year or not.
year = int(input("enter the year : "))
def yearcheck() :
    if year % 4 == 0 :
        print("leap year")
    else :
        print("not leap year")

yearcheck() 

#que : write the function to check the character is vowel or consonant.

char = input("enter the character : ")
def checking2() :
    vowels ="aeiouAEIOU"
    if char in vowels :
        print("vowel")
print("consonant")
checking2()

#que : write the function to find the largest no among 3 number.

def largest(a,b,c) :
    return max(a,b,c)

print(largest(100,50,60))

#que :write a function to calculate the sum from 1 to 100.
def sumcal() :
   return sum(range(1,101))
print(sumcal())

#que :write the function for multiplication table for given number.
def multi(num) :
    for i in range(1,11) :
        print(num,i,num * i)

multi(8)   

#que : 
    
def square(num2) :
    return num2 ** 2
print(square(8))

#que : write the function to calculate the factorial of number using loop.
def factorial(num) :
    fact = 1
    for i in range(1, num + 1) :
        fact *= i
    return fact
print(factorial(5))   

#que : write a function to check whether a number is prime.

def is_prime(num):
    if num <= 1:
        return False

    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

print(is_prime(11))

#que :write a function to calculate the sum of digits of a number. 

def sum_digits(num):
    total = 0
    while num > 0:
        total += num % 10
        num //= 10
    return total

print(sum_digits(123))


#que :write the fumction that accepts a number n and returns the sum of all numbers fron 1 to n.
def sum_n(n):
    return sum(range(1, n + 1))

print(sum_n(10))



