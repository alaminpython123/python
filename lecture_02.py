# firstName = str(input("Enter your first name "))
# print(len(firstName))

# str1= "Hi, $iam the $ symbol $99.99"
# print(str1.count("$"))

# user = int(input("Entered by from user "))
# if(user%2==0):
#     print("The user number is Even")
# elif(user%2==1):
#     print("The user number is ODD")
# elif(user <=0):
#     print("This is not a invalid number")

a = int(input("inter first number "))
b = int(input("inter secound number "))
c = int(input("inter third number "))

if a >= b and a >= c:
    print("first number largest: ", a)
elif b >= a and b >= c:
    print("Secound number largest: ", b)
elif c >= b and c >= a:
    print("third number largest: ", c)
