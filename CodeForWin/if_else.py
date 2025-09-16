# # 1

# a=int(input())
# b=int(input())
# print(f"Maximum is: {max(a,b)}")

# # 2

# a=int(input())
# b=int(input())
# c=int(input())
# print(f"Maximum is: {max(a,b,c)}")

# # 3

# a=int(input())
# if a>0:
#     print("Positive")
# elif a<0:
#     print("Negative")
# else:
#     print("Zero")

# # 4

# a=int(input())
# if a%5==0 and a%11==0:
#     print("Divisible by 5 and 11")
# else:
#     print("Not Divisible by 5 and 11")

# # 5

# a=int(input())
# if a%2==0:
#     print("Even")
# else:
#     print("Odd")

# # 6

# a=int(input())
# if a%100==0:
#     if a%400==0:
#         print("Leap Year")
#     else:
#         print("Not a Leap Year")
# elif a%4==0:
#     print("Leap Year")
# else:
#     print("Not a Leap Year")

# # 7

# a=input()
# if (ord(a)>=ord('A') and ord(a)<=ord('Z')) or (ord(a)>=ord('a') and ord(a)<=ord('z')):
#     print("Alphabet")
# else:
#     print("Not an Alphabet")
    
# # 8

# a=input()
# if a in ['a','e','i','o','u','A','E','I','O','U']:
#     print("Vowel")
# else:
#     print("Consonant")

# # 9

# a=input()
# if a in ['0','1','2','3','4','5','6','7','8','9']:
#     print("Digit")
# elif (ord(a)>=ord('A') and ord(a)<=ord('Z')) or (ord(a)>=ord('a') and ord(a)<=ord('z')):
#     print("Alphabet")
# else:
#     print("Special Character")

# # 10

# a=input()
# if (ord(a)>=ord('A') and ord(a)<=ord('Z')):
#     print("Uppercase")
# elif (ord(a)>=ord('a') and ord(a)<=ord('z')):
#     print("Lowercase")
# else:
#     print("Not an Alphabet")

# # 11

# a=int(input())
# if a==0:
#     print("Sunday")
# elif a==1:
#     print("Monday")
# elif a==2:
#     print("Tuesday")
# elif a==3:
#     print("Wednesday")
# elif a==4:
#     print("Thursday")
# elif a==5:
#     print("Friday")
# elif a==6:
#     print("Saturday")
# else:
#     print("Invalid Input")

# # 12

# a=int(input())
# if a in [1,3,5,7,8,10,12]:
#     print("31 Days")
# elif a in [4,6,9,11]:
#     print("30 Days")
# elif a==2:
#     print("28 or 29 Days(if leap year)")
# else:
#     print("Invalid Input")

# # 13

# a=int(input())
# if a>500:
#     n_5=a//500
#     a-=n_5*500
# if a>200:
#     n_2=a//200
#     a-=n_2*200
# if a>100:
#     n_1=a//100
#     a-=n_1*100
# if a>50:
#     n_50=a//50
#     a-=n_50*50
# if a>20:
#     n_20=a//20
#     a-=n_20*20
# if a>10:
#     n_10=a//10
#     a-=n_10*10
# print(f"500: {n_5}\n200: {n_2}\n100: {n_1}\n50: {n_50}\n20: {n_20}\n10: {n_10}\nRemaining Amount: {a}")

# # 14

# a=int(input())
# b=int(input())
# c=int(input())
# if a==0 or b==0 or c==0:
#     print("Not a Valid Triangle")
# else:
#         if a+b+c==180:
#             print("Valid Triangle")
#         else:
#             print("Not a Valid Triangle")

# # 15

# a=int(input())
# b=int(input())
# c=int(input())

# if a+b>c and b+c>a and c+a>b:
#     print("Valid Triangle")
# else:
#     print("Not a Valid Triangle")

# # 16

# a=int(input())
# b=int(input())
# c=int(input())
# if a+b>c and b+c>a and c+a>b:
#     if a==b and b==c:
#         print("Equilateral Triangle")
#     elif a==b or b==c or c==a:
#         print("Isosceles Triangle")
#     else:
#         print("Scalene Triangle")

# # 17

# a=int(input())
# b=int(input())
# c=int(input())
# d= b**2 - 4*a*c
# if d>0:
#     r1= (-b + d**0.5)/(2*a)
#     r2= (-b - d**0.5)/(2*a)
#     print(f"Roots : {r1} and {r2}")
# elif d==0:
#     r= -b/(2*a)
#     print(f"Root : {r}")
# else:
#     print("No Real Roots")

# # 18

# cp=int(input())
# sp=int(input())
# if sp>cp:
#     print("Profit",sp-cp)
# elif cp>sp:
#     print("Loss",cp-sp)
# else:
#     print("No Profit No Loss")    

# # 19

# phy=int(input())
# chem=int(input())
# bio=int(input())
# math=int(input())
# comp=int(input())

# p= (phy+chem+bio+math+comp)/5
# if p>=90:
#     print("Grade A")
# elif p>=80:
#     print("Grade B")
# elif p>=70:
#     print("Grade C")
# elif p>=60:
#     print("Grade D")
# elif p>=40:
#     print("Grade E")
# else:
#     print("Grade F")

# # 20

# a=int(input())
# if a<=10000:
#     hra=0.2*a
#     da=0.8*a
# elif a<=20000:
#     hra=0.25*a
#     da=0.9*a
# else:
#     hra=0.3*a
#     da=0.95*a
# print(f"HRA: {hra}\nDA: {da}\nGross Salary: {a+hra+da}")

# # 21

a=int(input())
if a<= 50:
    amt = a* 0.50
elif a<= 150:
    amt = 25 + (a-50) *0.75 #50*0.5=25
elif a<= 250:
    amt = 100 + (a-150) *1.20 #25+100*0.75=100
else:
    amt = 220 +(a-250) *1.50 #100+120*1.2=220
surcharge = 0.20 * amt
total_amt = amt + surcharge
print(f"Electricity Bill = Rs. {total_amt:.2f}")
