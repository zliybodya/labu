import csv

with open("sales.csv", "r") as t:
    reader = list(csv.reader(t))

corect = 0
fihnia = []

for row in range(1, len(reader)):
    try:
        reader[row][2] = int(reader[row][2])
        reader[row][3] = float(reader[row][3])
        corect += 1
        if len(reader[row]) > 4:
            corect -= 1
            fihnia.append(row)
    except:
        fihnia.append(row)
a = 0
for i in fihnia:
    reader.pop(i-a)
    a += 1
print(reader)

dict = {}
for i in reader[1:]:
    if i[1] in dict:
        dict[i[1]] += i[2]*i[3]
    else:
        dict[i[1]] = i[2]*i[3]
print(dict)
sum = 0
for key in dict:
    sum += dict[key]
print(sum)
max = max(dict, key=dict.get)
print(max)

with open("report.txt", "w") as t:
    if corect == 0:
        t.write("No data")
    else:
        t.write(f"Valid rows: {corect}\ninvalid rows: {fihnia}\n Revenue by product: {dict}\ntotal cost: {sum}\nbest cost: {max}")
