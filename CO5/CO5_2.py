line = []
with open("CO5/poem.txt","r") as f1,open("oddline.txt","w") as f2:
    count = 1
    for line in f1:
        if count%2!=0:
            f2.write(line)
        count+=1
print("oddline copied")
