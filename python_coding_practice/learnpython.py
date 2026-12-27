"""print("namastey youtube we are learning python")
hjbjhbughnkjniuhujklmioj"""
#print("qwerty")
"""this is not multiline comment this is docstring"""

#SheryiansSchool="students" pascal case

#sheryiansSchool="students" camel case

#sheryians_school="students" snake case

#a=-12
#print(type(a))

#b=34.5
#print(type(b))

#a=12/3
#print(type(a))

#a=12j
#print(type(a))

#a="bhgyugkjnuih"
#print(type(a))

#a=True
#print(type(a))

#a=False
#print(type(a))

#a="A"
#print(ord(a))

#a=65
#print(chr(a))

#a="hello brother"
#print(ord(a[1]))

#a=101
#print(chr(a))

#a="hello brother"
#print(a[0:5:1])
#print(a[6::1])

#a="hello brother"
#print(a[::])

#a=12
#a=str(a)
#print(type(a))

#a=97
#print(bool(a))

#a="False"
#print(bool(a))

#name="qwerty"
#age=100
#print("hello my name is",name,"and my age is",age)
#name="qwerty"
#age=100
#print(f"hello my name is {name} and my age is {age}")

#age=input("hello what is your age")
#print(age)
#print("hello what is your age")
#age=input()
#print(age)

#a=12
#b=20
#print(a+b)

#a=5
#b=20
#print(b/a)
#print(b//a)

#a=5
#b=48
#print(b/a)
#print(b//a)
#print(33>=10)
#print(10<=9)

# a=12
# a=str(a)
# print(a)

# user= int (input("please enter a number: "))
# print(f"you entered {user}")

# user= input("please enter your age: ")
# print(f"your age is {user}.")

#print(126>130)
#print((456 == 456) != (235 == 236))
#print(12 < 10 or 45 == 56 or 69 > 70 or 15 != 13)
#print(True and bool(0))

# print("please enter two numbers to check greater between them")
# try:
#     number1=int (input("please enter first number: "))
#     number2=int (input("please enter second number: "))
#     if number1>number2:
#         print(f"{number1} is greater than {number2}")
#     elif number2>number1:
#         print(f"{number2} is greater than {number1}")
#     else:
#         print(f"{number1} is equal to {number2}") 
# except ValueError:
#     print("Please enter a valid number")

# number1,number2= input ("please enter two numbers: ").split()
# if number1>number2:
#     print(f"{number1} is greater")
# else:
#     print(f"{number2} is greater") 

# gender= input("which gender you belong to? Type 'M' if you are male and 'F' if you are female: ")
# if (gender=="M" or gender=="m"):
#      print("Good morning sir, welcome to the club.")
# elif (gender=="F" or gender=="f"):
#      print("Good morning ma'am, welcome to the club")
# else:
#     print("please enter a valid character")

# gender = input("Enter your gender (M/F): ").lower()

# if gender == "m":
#     print("Good morning Sir, welcome to the club.")

# elif gender == "f":
#     print("Good morning Ma'am, welcome to the club.")

# else:
#     print("Please enter a valid character.")

# number=  int (input("please enter a number to check if it is even or odd: "))
# if number%2==0:
#     print(f"{number} it is an even number.")
# else:
#     print(f"{number} it is an odd number.")

# try:
#     number = int(input("Please enter a number to check if it is even or odd: "))

#     if number % 2 == 0:
#         print(f"{number} is an even number.")
#     else:
#         print(f"{number} is an odd number.")

# except ValueError:
#     print("Please enter a valid number.")

# print("please enter your name and age to know if you are valid voter or not")
# name= input("please enter your name: ")
# try:
#     age= int (input("please enter your age: "))
#     if age<0:
#         print("please enter a valid age")
#     elif age>=18:
#         print(f"Hello {name.title()} you are a valid voter.")
#     else:
#         print(f"Hello {name.title()} you are not a valid voter.")
#         print(f"You can vote after {18-age} years.")
# except ValueError:
#     print("please enter a valid age")

# name, age = input("Enter your name and age: ").split()

# try:
#     age = int(age)

#     if age >= 18:
#         print(f"Hello {name.title()}, you are a valid voter.")
#     else:
#         print(f"Hello {name.title()}, you are not a valid voter.")

# except ValueError:
#     print("Please enter a valid age.")

# name, age = input("Enter your name and age: ").rsplit(" ", 1)

# try:
#     age = int(age)

#     if age >= 18:
#         print(f"Hello {name.title()}, you are a valid voter.")
#     else:
#         print(f"Hello {name.title()}, you are not a valid voter.")

# except ValueError:
#     print("Please enter a valid age.")

# try:
#     leap_year=int(input("Enter a year to find out if its leap year or not: "))
#     if leap_year%4==0 and leap_year%100!=0:
#         print(f"{leap_year} is a leap year.")
#     elif leap_year%400==0:
#         print(f"{leap_year} is a leap year.")
#     else:
#         print(f"{leap_year} is not a leap year.")
# except:
#     print("please enter a valid year")

# try:
#     temp=int(input("Enter your city temperature to see your city weather lies in which zone: "))
#     if temp<0:
#         print("Freezing Cold")
#     elif 0<=temp<10:
#         print("Very Cold")
#     elif 10<=temp<20:
#         print("Cold")
#     elif 20<=temp<30:
#         print("Pleasant")
#     elif 30<=temp<=40:
#         print("Hot")
#     else:
#         print("Very Hot")
# except:
#     print("Please enter a valid temperature.")

# number=range(1,21,1)
# for i in number:
#     print(i)

# for i in range(1,21,1):
#     print(i)

# for i in range(21):
#     print(i)

# for i in range(16,0,-1):
#     print(i)

# for i in range(-5,-16,-1):
#     print(i)

# for i in range(5,51,5):
#     print(i)

# table=int(input("which table you want to print: "))
# for i in range(table,table*10+1,table):
#     print(i)

# text="Hello Brother How Are You"
# for i in range(len(text)):
#     print(text[i])

# text="Hello Brother How Are You"
# for i in text:
#     print(i)

# for i in range(1,51):
#     if i==30:
#         break
#     else:
#         print(i)

# for i in range(1,51):
#     if i==30:
#         break
#     print(i)

# for i in range(1,11):
#     if i==5:
#         continue
#     print(i)

# for i in range(1,11):
#     if i==5:
#         print("Break statement is executed")
#         break
#     print(i)
# else:
#     print("Break statement is not executed")

# for i in range(1,11):
#     if i==15:
#         print("Break statement is executed")
#         break
#     print(i)
# else:
#     print("Break statement is not executed")

# number=int(input("Enter how many times you want to print Helloworld!: "))
# message="Helloworld!"
# for i in range(number):
#     print(message)

# try:
#     number=int(input("Print natural number upto n: "))
#     for i in range(1,number+1):
#         print(i)
# except ValueError:
#     print("Please enter a valid number.")

# try:
#     number=int(input("Print natural number upto n times backward: "))
#     for i in range(number,0,-1):
#         print(i)
# except ValueError:
#     print("Please enter a valid number.")

# try:
#     number=int(input("Enter number to print its table: "))
#     for i in range(1,11):
#         print(f"{number}*{i}={number*i}")
# except ValueError:
#     print("Please enter a valid number.")

# try:
#     number=int(input("Enter a number to find sum upto n terms: "))
#     total=0
#     for i in range(1,number+1):
#         total=total+i
#     print(total)
# except ValueError:
#     print("Please enter a valid number.")

# try:
#     number=int(input("Enter a number to find sum upto n terms: "))
#     total=0
#     for i in range(1,number+1):
#         total=total+i
#         print(i,end="")
#         if i<number:
#             print("+",end="")
#     print("=",total)
# except ValueError:
#     print("Please enter a valid number.")


# try:
#     number=int(input("Enter a number to find factorial: "))
#     factorial=1
#     for i in range(1,number+1):
#         factorial=factorial*i
#         print(i,end="")
#         if i<number:
#             print("*",end="")
#     print("=",factorial)
# except ValueError:
#     print("Please enter a valid number.")

# try:
#     number=int(input("Enter a number to find sum upto n terms, sum of even terms and sum of odd terms: "))
#     total=0
#     even=0
#     odd=0
#     total_terms=[]
#     even_terms=[]
#     odd_terms=[]
#     for i in range(1,number+1):
#         total+=i
#         total_terms.append(str(i))
#         if i%2==0:
#             even+=i
#             even_terms.append(str(i))
#         else:
#             odd+=i
#             odd_terms.append(str(i))
#     print(f"sum of n terms: {"+".join(total_terms)+"="+str(total)}")
#     print(f"sum of even terms: {"+".join(even_terms)+"="+str(even)}")
#     print(f"sum of odd terms: {"+".join(odd_terms)+"="+str(odd)}")
# except ValueError:
#     print("Please enter a valid number.")

# try:
#     number=int(input("Please enter a number to get factors: "))
#     factor_term=[]
#     for i in range(1,number+1):
#         if number%i==0:
#             factor_term.append(str(i))
#     print(f"Factors of {number} are: {",".join(factor_term[:-1])} & {factor_term[-1]}")
# except ValueError:
#     print("Please enter a valid number")

# try:
#     number=int(input("Please enter a number to get factors and check if it is a perfect number or not: "))
#     factor_term=[]
#     perfect_term=[]
#     perfect=0
#     for i in range(1,number+1):
#         if number%i==0:
#             factor_term.append(str(i))
#     for i in range(1,number):       
#         if number%i==0:
#             perfect_term.append(str(i))
#             perfect+=i
#     print(f"Factors of {number} are: {",".join(factor_term[:-1])} & {factor_term[-1]}")
#     if perfect==number:
#         print(f"{number} is a perfect number as: {"+".join(perfect_term)}={perfect}={number} so, it is a perfect number.")
#     else:
#         print(f"{number} is not a perfect number as: {"+".join(perfect_term)}={perfect}≠{number} so, it is not a perfect number.")
# except ValueError:
#     print("Please enter a valid number")

# try:
#     number=int(input("Please Enter a number to check whether the number is prime or not: "))
#     prime_term=[]
#     for i in range(1,number+1):
#         if number%i==0:
#             prime_term.append(str(i))
#     if len(prime_term)==2:
#         print ("It is a Prime Number")        
#     else:
#         print("It is not a Prime Number.")
# except ValueError:
#     print("Please Enter a valid Number.")

# try:
#     number = int(input("Please enter a number to check whether the number is prime or not: "))

#     if number <= 1:
#         print("It is not a Prime Number.")
#     else:
#         prime_term = []

#         for i in range(1, number + 1):
#             if number % i == 0:
#                 prime_term.append(i)

#         if len(prime_term) == 2:
#             print("It is a Prime Number.")
#         else:
#             print("It is not a Prime Number.")

# except ValueError:
#     print("Please enter a valid Number.")

# text=input("Please Enter a string to reverse it: ")
# print(text)
# for i in range(len(text)):
#     reverse=text[::-1]
# print(reverse) 

# text=input("Please Enter a string to reverse it: ")
# print("Original String=",text)
# reverse=""
# for i in range(len(text)-1,-1,-1):
#     reverse+=text[i]
# print("Reversed String=",reverse)

# text=input("Please Enter a string to reverse it and also check if it is pallindrome or not: ")
# print("Original String=",text)
# reverse=""
# for i in range(len(text)-1,-1,-1):
#     reverse+=text[i]
# print("Reversed String=",reverse)
# if reverse==text:
#     print(text,"Is a Pallindrome")
# else:
#     print(text,"Is not a Pallindrome")

# text=input("Please Enter a string to check how many letters, digits and special symbols are used: ")
# print("Your Original string is: ",text)
# letters=[]
# digits=[]
# special_symbols=[]
# for i in text:
#     if i.isalpha():
#         letters.append(i)
#     elif i.isdigit():
#         digits.append(i)
#     else:
#         special_symbols.append(i)
# print("Chars: ",len(letters))
# print("Digits: ",len(digits))
# print("Symbol: ",len(special_symbols))

# text=input("Please Enter a string to check how many letters, digits and special symbols are used: ")
# print("Your Original string is: ",text)
# letters=0
# digits=0
# special_symbols=0
# for i in text:
#     if i.isalpha():
#         letters+=1
#     elif i.isdigit():
#         digits+=1
#     else:
#         special_symbols+=1
# print("Chars: ",letters)
# print("Digits: ",digits)
# print("Symbol: ",special_symbols)

# a=1
# while a<=30:
#     print(a)
#     a+=1
# try:
#     number=int(input("Please enter a number to separate it and print it on new line: "))
#     reverse=int(str(abs(number))[::-1])
#     temp=reverse
#     store=""
#     if temp==0:
#         print("0")
#     while temp!=0:
#         new=temp%10
#         store+=str(new)
#         temp=temp//10
#     print(*store,sep="\n")
# except ValueError:
#     print("Invalid number")

# try:
#     number = int(input("Please enter a number: "))
#     number = abs(number)

#     reverse = 0
#     temp = number

#     while temp != 0:
#         digit = temp % 10
#         reverse = reverse * 10 + digit
#         temp = temp // 10

#     while reverse != 0:
#         digit = reverse % 10
#         print(digit)
#         reverse = reverse // 10

#     if number == 0:
#         print(0)

# except ValueError:
#     print("Invalid number")

# try:
#     number=int(input("Please enter a number to reverse it: "))
#     sign=-1 if number<0 else 1
#     number=abs(number)
#     temp=number
#     reverse=0
#     while temp!=0:
#         digit=temp%10
#         reverse=reverse*10+digit
#         temp=temp//10
#     print(sign*reverse)
# except ValueError:
#     print("Invalid Number")


# try:
#     number = int(input("Please enter a number to reverse it: "))
#     number=str(number)
#     if number.startswith("-"):
#         reverse = "-" + number[:0:-1]
#     else:
#         reverse = number[::-1]

#     print(reverse)

# except ValueError:
#     print("Invalid Number")

# try:
#     number=int(input("Please enter a number to reverse it: "))
#     sign=-1 if number<0 else 1
#     number=abs(number)
#     temp=number
#     reverse=0
#     while temp!=0:
#         digit=temp%10
#         reverse=reverse*10+digit
#         temp=temp//10
#     print("Reversed number is:",sign*reverse)
#     if sign*number==sign*reverse:
#         print(f"It is also a pallindromic Number as {sign*number} = {sign*reverse}")
#     else:
#         print(f"It is not a pallindromic number as {sign*number} ≠ {sign*reverse}")
# except ValueError:
#     print("Invalid Number")

# import random
# number1=random.randint(1,100)
# guess=0
# print(number1)
# try:
#     while True:
#         number2=int(input("Guess number between 1 to 100: "))
#         if number1 == number2:
#             guess+=1
#             print(f"You correctly guessed the number in {guess} tries")
#             break
#         elif number1 > number2:
#             guess+=1 
#             print("Incorrect guess please go a little higher")
#         elif number1 < number2:
#             guess+=1
#             print("Incorrect guess please go a little lower")
# except ValueError:
#     print("Invalid Number")   

# def hi():
#     print("qwerty")
# hi()

# def sum(a,b):
#     print(f"The sum is {a+b}")
# sum(2,3)

# def details(name,age):
#     print(f"Your name is {name} and your age is {age}")
# details(age=10,name="qwerty")

# def sum(a,b=45):
#     print(f"The sum is {a+b}")
# sum(2)

# def sum(a,b=45):
#     print(f"The sum is {a+b}")
# sum(2,3)

# def pallindrome(str):
#     rev=""
#     for i in range(len(str)-1,-1,-1):
#         rev+=str[i]
#     if rev==str:
#         print("Pallindrome")
#     else:
#         print("Not a pallindrome")
# pallindrome("naman")
# pallindrome("qwerty")

# def hello():
#     return "Hello how are you"
# print(hello())

# a=4,5,6
# print(a)

# a=[12,13,True,print()]
# print(a)

# a=[12,13,True,print()]
# print(a[1])

# a=[12,13,True,print()]
# print(a[2])

# a=[12,13,True,print()]
# print(a[0:3:1])

# a=[12,13,True,print()]
# print(a[-1])

# a=[12,13,11,21.5,74,85.9]
# for i in range(len(a)):
#     print(a[i])

# a=[12,13,11,21.5,74,85.9]
# for i in a:
#     print(i)

# a=[12,13,11,21.5,74,85.9]
# a.append(1)
# print(a)

# a=[12,13,11,21.5,74,85.9]
# a.insert(3,7)
# print(a)

# a=[12,13,11,21.5,74,85.9]
# a.extend([3,7,5])
# print(a)

# a=[12,13,11,21.5,74,85.9]
# a.remove(13)
# print(a)

# a=[12,13,11,13,21.5,74,85.9]
# a.remove(13)
# print(a)

# a=list(map(int,input("Enter numbers in a list: ").split()))
# print(a)

# a=[int(input("Enter 5 numbers: ")) for i in range(5)]
# print(a)

# try:
#     numbers=list(map(int,input("Enter numbers in a list: ").split()))
#     print("Positive numbers are: ")
#     for i in numbers:
#         if i>=0:
#             print(i)
#     print("Negative numbers are: ")
#     for i in numbers:
#         if i<0:
#             print(i)
# except ValueError:
#     print("Enter valid numbers")

# try:
#     number=list(map(int,input("Enter numbers to find mean: ").split()))
#     sum=0
#     for i in number:
#         sum+=i
#     print("Your mean is: ",sum/len(number))
# except ValueError:
#     print("Please Enter valid numbers")

# try:
#     number=list(map(int,input("Enter numbers to find greatest among them: ").split()))
#     greatest=number[0]
#     index=0
#     for i in range(len(number)):
#        if number[i]>greatest:
#             greatest=number[i]
#             index=i
#     print(f"Greatest number is {greatest} and is at index {index}")
# except ValueError: 
#     print("Please enter valid numbers")
# except IndexError:
#     print("Please enter at least one value")

# try:
#     number=list(map(int,input("Please enter numbers to find greatest among them: ").split()))
#     if not number:
#         print("Please enter at least one number")
#     else:
#         index=number.index(max(number))
#         print("Greatest number is:",max(number))
#         print("And it is at index: ",index)
# except ValueError:
#     print("Please enter valid numbers")

# try:
#     number=list(map(int,input("Please enter numbers to find greatest and second greatest numbers among them: ").split()))
#     greatest=number[0]
#     second_greatest=0
#     index=0
#     second_index=0
#     for i in range(len(number)):
#         if number[i]>greatest:
#             second_greatest=greatest
#             second_index=number.index(second_greatest)
#             greatest=number[i]
#             index=i
#         elif number[i]>second_greatest:
#             second_greatest=number[i]
#             second_index=number.index(second_greatest)
#     print(f"Greatest number is {greatest} and is at index {index} and second greatest number is {second_greatest} and it is at index {second_index}")
# except ValueError:
#     print("Please enter valid numbers")
# except IndexError:
#     print("Please enter at least one number")


# try:
#     number = list(map(int, input("Please enter numbers: ").split()))

#     if len(number) < 2:
#         print("Please enter at least two numbers")

#     else:
#         greatest = number[0]
#         second_greatest = float('-inf')

#         index = 0
#         second_index = 0

#         for i in range(len(number)):

#             if number[i] > greatest:
#                 second_greatest = greatest
#                 second_index = index

#                 greatest = number[i]
#                 index = i

#             elif number[i] > second_greatest and number[i] < greatest:
#                 second_greatest = number[i]
#                 second_index = i

#         if second_greatest == float('-inf'):
#             print("No second distinct greatest number exists")
#         else:
#             print(f"Greatest number is {greatest} at index {index}")
#             print(f"Second greatest number is {second_greatest} at index {second_index}")

# except ValueError:
#     print("Please enter valid numbers")

# try:
#     number=list(map(int,input("Enter numbers in list: ").split()))
#     greatest=number[0]
#     print(number)
#     for i in range(len(number)-1):
#         if number[i]>number[i+1]:
#             continue
#         elif number[i]<number[i+1]:
#             continue
#         else:
#             print("List is not sorted")
#             break
#     else:
#         print("list is sorted")
# except ValueError:
#     print("Enter valid numbers")
# except IndexError:
#     print("Please enter at least one number")

# try:
#     number = list(map(int, input("Enter numbers in list: ").split()))
#     print(number)

#     ascending = True
#     descending = True

#     for i in range(len(number)-1):
#         if number[i] > number[i+1]:
#             ascending = False

#         if number[i] < number[i+1]:
#             descending = False

#     if ascending:
#         print("List is sorted in ascending order")

#     elif descending:
#         print("List is sorted in descending order")

#     else:
#         print("List is not sorted")

# except ValueError:
#     print("Enter valid numbers")


# try:
#     number = list(map(int, input("Please enter numbers: ").split()))

#     for i in range(len(number) - 1):
#         if number[i] > number[i + 1]:
#             print("List is not sorted")
#             break
#     else:
#         print("List is sorted")

# except ValueError:
#     print("Please enter valid numbers")

# except IndexError:
#     print("Please enter at least one number")

# d1={10:100,20:200,30:300,40:400,50:500}
# d2={40:400,50:500,60:600,70:700,80:800}
# for i in d2:
#     d1[i]=d2[i]
# print(d1)


# d1={10:100,20:200,30:300,40:400,50:500}
# d2={40:400,50:500,60:600,70:700,80:800}
# for i in d2:
#     if i in d1.keys():
#         d1[i] += d2[i]
#     else:
#         d1[i] = d2[i]
# print(d1)

# d1={10:100,20:200,30:300,40:400,50:500}
# sum=0
# for i in d1:
#     sum+=d1[i]
# print(sum)

# a=[11,23,87,94,11,11,94,23,87,87,23,87,23,23,55,23,23]
# d={}
# for i in a:
#     if i in d:
#         a==d.keys()
#         d+=1
#     else:
#         d.keys()==a
# print(d)

# a=[11,23,87,94,11,11,94,23,87,87,23,87,23,23,55,23,23]

# d={}

# for i in a:
#     if i in d:
#         d[i] += 1
#     else:
#         d[i] = 1

# print(d)

# class Factory:
#     def __init__(self,material,zips,pockets):
#         self.material=material
#         self.zips=zips
#         self.pockets=pockets

#     def show(self):
#         print(f"your object details are {self.material}, {self.zips}, {self.pockets}")

# reebok=Factory("leather",5,4)
# campus=Factory("cotton",5,5)
# print(reebok.material)
# reebok.show()

# class hi:
#     def show(self):
#         print("How are you")
#     @classmethod
#     def hello(cls):
#         print("hello brother how are you")

# a=hi()
# a.show()
# a.hello()

# class Factory:
#     a="i am an attribute inside class factory"
#     def hello(self):
#         print("i am a method inside class factory")

# class Factory_pune(Factory):
#     pass

# obj=Factory_pune()
# print(Factory_pune.a)
# obj.hello()

# class Details:
#     def __init__(self,name):
#         self.name=name
#     def show(self):
#         print(f"hello my name is {self.name}")

# class person1(Details):
#     pass

# obj=person1("karan")
# obj.show()


# class Details:
#     def __init__(self,name):
#         self.name=name
#     def show(self):
#         print(f"hello my name is {self.name}")

# class person1(Details):
#     def __init__(self,name,age):
#         super().__init__(name)
#         self.age=age
#     def show(self):
#         print(f"hello my name is {self.name},{self.age}")
# obj=person1("karan",99)
# obj1=Details("anuj")
# obj.show()
# obj1.show()


# class animal:
#     name1="lion"

# class human:
#     name2="amit"

# class robots(animal,human):
#     name3="simon"

# obj=robots()
# print(obj.name1)
# print(obj.name2)
# print(obj.name3)


# Multilevel Inheritence

# class Factory:
#     def __init__(self,material,zips):
#         self.material=material
#         self.zips=zips

# class BhopalFactory(Factory):
#     def __init__(self,material,zips,colour):
#         super().__init__(material,zips)
#         self.colour=colour

# class PuneFactory(BhopalFactory):
#     def __init__(self,material,zips,colour,pockets):
#         super().__init__(material,zips,colour)
#         self.pockets=pockets


# class Animal:
#     def show(self):
#         print("Hello")
# class Human:
#     def show(self):
#         print("Namaste")

# obj=Animal()
# obj1=Human()

# obj.show()
# obj1.show()


# class Factory:
#     a="pune"
#     def show(self):
#         print("Hello Pune Factory")
# obj=Factory()
# obj.show()
# print(obj.a)
# obj.a="surat"
# print(obj.a)


# class Factory:
#     __a="pune"
#     print(__a)
#     def show(self):
#         print("Hello pune factory")
#         print(Factory.__a)
# obj=Factory()
# obj.show()


# class Demo:
#     def __init__(self):
#         self.name="Rohan"
#         self._age=21
#         self.__salary=150000

#     def show(self):
#         print("public",self.name)
#         print("protected",self._age)
#         print("private",self.__salary)

# obj=Demo()
# obj.show()


# from abc import ABC, abstractmethod

# class abstract(ABC):
#     @abstractmethod
#     def perimeter(self):
#         pass
#     @abstractmethod
#     def area(self):
#         pass

# class square(abstract):
#     def __init__(self,side):
#         self.side=side
# class circle(abstract):
#     def __init__(self,radius):
#         self.radius=radius
#     def perimeter(self):
#         print("created perimeter")
#     def area(self):
#         print("created area")

# obj=circle(7)


# class Person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age 
#     def __str__(self):
#         return f"How are you,your name is {self.name}"
#     def __add__(self, other):
#         sum=0
#         for i in other:
#             sum=sum+i.age
#         return f"sum of age is {self.age+sum}"
# obj=Person("sandeep",10)
# print(obj)
# obj.__init__("Amit",15)
# print(obj.name)
# obj1=Person("satyam",11)
# obj2=Person("sumit",4)
# print(obj+(obj1,obj2))


# class Practice:
#     @property
#     def show(self):
#         print("hello")

# obj=Practice()
# obj.show


# def decorate(func):
#     def wrapper(a,b):
#         print("the addition is")
#         func(a,b)
#         print("addition complete")
#     return wrapper
# @decorate
# def addition(a,b):
#     print(f"your total is {a+b}")

# addition(10,5)


# def addition(*args):
#     sum=0
#     for i in args:
#         sum+=i
#     print(sum)

# addition(5+10+15+20)


# def information(**kwargs):
#     print("Your information is:\n")
#     for i in kwargs:
#         print(f"{i}:{kwargs[i]}")

# information(name="sumit",age=23,designation="AI/ML",location="Banglore")


# a=9
# print("even") if a%2==0 else print("odd")


# l=[]
# for i in range (1,21):
#     if i%2==0:
#         l.append(i)
# print(l)


# l=[i for i in range(1,21) if i%2==0]
# print(l)


# l={i:i**2 for i in range(1,11)}
# print(l)


# result=lambda a,b:a+b
# print(result(12,13))

# result=lambda a:"even" if a%2==0 else "Odd"
# print(result(5))


# l=[1,2,3,4,5]
# result=map(lambda x:x*2,l)
# print(list(result))

# l=[1,2,3,4,5]
# def double(x):
#     return x*2
# result=map(double,l)
# print(list(result))


# def even(x):
#     if x%2==0:
#         return True
#     else:
#         return False
# a=[1,2,3,4,5,6,7,8,9]
# result=filter(even,a)
# print(list(result))


# a=[1,2,3,4,5,6,7,8,9]
# result=filter(lambda x:True if x%2==0 else False,a)
# print(list(result))

