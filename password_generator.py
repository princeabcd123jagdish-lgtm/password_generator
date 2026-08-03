import random
def pass_length():
    l=int(input("Enter the length of password that you want : "))
    string="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()?"
    password=""
    for i in range(0,l):
        ind=random.randint(0, len(string)-1)
        password+=string[ind]
    return password
while True:
    choice=int(input("Enter 1 for random password and 2 for exit: "))
    if choice==1:
        print("Your password is : ",pass_length())
    elif choice==2:
        print("Thank you for using the password generator.")
    else:
        print("Invalid choice selected")
