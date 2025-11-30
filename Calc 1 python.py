#!/usr/bin/env python
# coding: utf-8

# In[7]:


print("hello world")
print("We are getting back into coding")

a = int(input("What number are you thinking of?: "))
c = input("What is the operator to use? i.e +, - , * , / : ")
b = int(input("What is the second number you are thinking of?: "))


if c == "+":
    print(a + b)
elif c == "-":
    print(a - b)
elif c == "*":
    print(a * b)
elif c == "/":
    print(a/b)
else:
    print("Please run the program again, error has occur")
    
#Quick calc code, using this to do testing. Enjoy!
#Kicker5045
    

