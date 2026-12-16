marks  = 35

if marks >= 90:
    print("Grade : O")
elif marks >= 75 :
    print("Grade : A")
elif marks >= 60 :
    print("Grade : B")


else :
    print("Grade : P")


for i in range(1,5):
    print(i)


y = 1
while y <=5:
    print(y)
    y += 1

for i in range(5):
    if i == 3:
        continue
    print(i)

for i in range(1,4):
    print("*"*i)