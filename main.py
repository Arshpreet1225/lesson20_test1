def addition(num1,num2):
    return num1+num2
def subtraction(num1,num2):
    return num1-num2
def division(num1,num2):
    if num2==0:
        raise ZeroDivisionError ("cannot divide by zero")
    return num1/num2
def multiplication(num1,num2):
    return num1*num2
print("select your choice:")
print("1. addition")
print("2. subtraction")
print("3. division")
print("4. multiplication")
choice=int(input("please slect your choice:"))
try:
   a=float(input("enter a number:"))
   b=float(input("enter another number:"))
   if choice==1:
       print("your result is", addition(a,b))
   elif choice==2:
       print("your result is",subtraction(a,b))
   elif choice==3:
       print("your result is ", division(a,b))
   elif choice==4:
       print("your result is", multiplication(a,b))
   else:
       print("invalid")
except ValueError:
    print("please enter valid numbers")
except ZeroDivisionError as ex:
    print("error",ex)


       