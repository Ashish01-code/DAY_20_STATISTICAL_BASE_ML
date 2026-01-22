#!/usr/bin/env python
# coding: utf-8

# In[11]:


import csv
import os
num=[]
n=int(input("ENTER THE LIMIT OF LIST : "))
print("ENTER THE NUMBERS")
for i in range(n):
    num.append(int(input()))
total=sum(num)
average=total/n
with open(r"E:\TEST\CALCULATOR.csv","w",newline="") as f:
    writer=csv.writer(f)
    writer.writerow(["NUMBERS"])
    for number in num:
        writer.writerow([number])
    writer.writerow([])
    writer.writerow(["SUM=",total])
    writer.writerow(["AVERAGE=",average])
print("SUM : ",total)
print("AVERAGE : ",average)
print("DATA SAVED TO CSV")
print("DO YOU WANT TO VIEW IN EXCEL ,ENTER YES/NO!!")
choice=input("ENTER YOUR CHOICE")
if choice=="YES":
    os.startfile(r"E:\TEST\CALCULATOR.csv")
elif choice=="NO":
    print("OKAY")
else:
    print("INVALID CHOICE")



# In[ ]:




