x=int(input("Enter value of x:"))
y=int(input("Enter value of y:"))
ch=input("input a character(,+ , - , * , /) ")
if ch=='+':
   print(x,"+",y,"=",x+y)
elif ch=='-':
   print(y,"-",x,"=",y-x)
elif ch=='*':
   print(x,"x",y,"=",y*x)
elif ch == '/':
    if y != 0:
        print(x, "/", y, "=", x / y)
    else:
        print("Error: Cannot divide by zero")

else:
    print("Invalid operator")
   
#elif ch=='/':
  # print(x,"%",y,"=",x/y)
# elif ch=='-'
   # print(y,"-",x,"=",y-x)
          
            