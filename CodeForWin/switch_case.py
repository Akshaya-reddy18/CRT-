# # 1

# a=int(input())
# match a:
#     case 0:
#         print("Sunday")
#     case 1:
#         print("Monday")
#     case 2:
#         print("Tuesday")
#     case 3:
#         print("Wednesday")
#     case 4:
#         print("Thursday")
#     case 5:
#         print("Friday")
#     case 6:
#         print("saturday")
#     case _:
#         print("Invalid Input")

# # 2

# a=int(input())
# match a:
#     case 1 / 3 / 5 / 7 / 8 / 10 / 12:
#         print("31 days")
#     case 4 / 6 / 9 / 11:
#         print("30 days")
#     case 2:
#         print("28 or 29 days (if leap year)")
#     case _:
#         print("Invalid Input")

# # 3

# a=input()
# match a:
#     case 'a' | 'e' | 'i' | 'o' | 'u' | 'A' | 'E' | 'I' | 'O' | 'U':
#         print("Vowel")
#     case _:
#         print("Consonant")

# # 4

# a=int(input())
# match a:
#     case a if a%2==0:
#         print("Even")
#     case _:
#         print("Odd")

# # 5

# a=int(input())
# b=int(input())
# match a-b:
#     case a if a>b:
#         print(a)
#     case _:
#         print(b)

# # 6

# a=int(input())
# match a:
#     case a if a>0:
#         print("Positive")
#     case 0:
#         print("Zero")
#     case _:
#         print("Negative")

# # 7

# a=int(input())
# b=int(input())
# c=int(input())
# d= b**2 - 4*a*c
# match d:
#     case d if d>0:
#         r1= (-b + d**0.5)/(2*a)
#         r2= (-b - d**0.5)/(2*a)
#         print("Roots are:",r1,r2)
#     case 0:
#         r= -b/(2*a)
#         print("Roots are:",r)
#     case _:
#         print("No Real Roots")

# # 8

a=int(input())
b=int(input())
op=input()
match op:
    case '+':
        print(a+b)
    case '-':
        print(a-b)
    case '*':
        print(a*b)
    case '/':
        if b!=0:
            print(a/b)
        else:
            print("Division by zero not possible")
    case '%':
        if b!=0:
            print(a%b)
        else:
            print("Division by zero not possible")
    case _:
        print("Invalid Operator")