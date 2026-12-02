lines = []
with open("CO5/poem.txt", "r") as file:
    for line in file:
        lines.append(line.strip())
print(lines)
