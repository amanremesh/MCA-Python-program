import csv
f=open("CO5/student.csv","r") 
data=csv.reader(f)
for i in data:
    print(i[1])