#random.random() shows any random number without any limits
#random.randint() shows number between our range
#random.choice()  it will shows choice based on our options useful for games




import time
import random

low = 1
high = 100

options = ("truth","dare")
#number = (random.random())
persons = ("bhanu","leela","ritwik","mahesh")
person = random.choice(persons)
#print(person)

time.sleep(1)
option = random.choice(options)

print(option)