import string

def checker(pwd):
    score = 0
    

    if len(pwd) >= 8:
        score += 1
    else:
        print("Use at least 8 characters")
    if any(c.isupper() for c in pwd):
        score += 1
    else:
        print("Add an uppercase letter")
    if any(c.islower() for c in pwd):
        score += 1
    else:
        print("Add a lowercase letter")
    if any(c.isdigit() for c in pwd):
        score += 1
    else:
        print("Add a digit")
    if any(c in string.punctuation for c in pwd):
        score += 1
    else:
        print("Add a special character")

    
    return score

pwd = input("Enter password: ")
score = checker(pwd)
print("Score:", score, "/ 5")

if score < 5 :
    pwd = input("Enter password: ")
    checker(pwd)
else :
    print("Password saved successfully!!")
