#Pattern  * * * *
     #     * * * *
      #    * * * *
       #   * * * *


for i in range(1,5) :
    for j in range(1,5) : 
      print("*", end = " ")
    print()     


# *
# * *
# * * *
# * * * *

for i in range(0,6):
    for j in range(0,i):
        print("*",end=" ")
    print() 

#pattern 1
        # 1 2
        #1 2 3
        # 1 2 3 4


n = int(input("Enter the rows"))

for i  in range(1,n+1):
  for j in range(1,i):
   print(j , end = " ")
  print() 

#pattern 1
       #22
       #333
       #4444
       #55555

for i in range(0,6):
   for j in range(1,i+1):
      print(i,end= " ")
   print()

#pattern * * * *
        #* * *
        #* *
        #*


n = int(input("Enter the no of rows :"))

for i in range(1,n+2):
   for j in range(1 ,i ) :
      print((n-i+2)*"*",end = " ")
      break
   print()


#pattern 12345
       # 1234
       #123
       #12
       #1


n = int(input("Enter the no of rows :"))

for i in range(1,n+2):
   for j in range(1 ,(n-i+2)) :
      print((j),end = " ")
      
   print()

#pattern    1
        # 1 0
        #1 0 1
        #1 0 1 0
        #1 0 1 0 
        
n = int(input("Enter the no of rows :"))
for i  in range(1,n+1):
  for j in range(1,i):
    if j%2 != 0 :
        print(1,end= " ")
    else:
        print(0,end = " ")
  print() 

#pattern  0 1 
    #0 1 0 1 
    #0 1 0 1 0 1 
    #0 1 0 1 0 1 0 1


n = int(input("Enter the no of rows :"))

for i in range(0,n+1):
    if i % 2 == 0:
        start = 1
    else:
        start = 0
        for j in range(0,i+1):
            print(start,end =" ")
            start = 1-start
        print()