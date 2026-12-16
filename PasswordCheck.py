password = input("Enter password :")

if len(password) < 8 :
    print("Password length should be greater than 8.")
elif password.isdigit == 0 :
    print("Password must contain a digit.")
elif not password.isalpha :
    print("Password should not contain any spaces..")
else :
    print("Password saved")
