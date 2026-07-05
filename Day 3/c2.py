# read text file and find word frequency using dictionary

fp = open("file.txt", "r")

list1 = []
dict1 = {}

for i in fp:
    list1.append(i.split("\n")[0])

print(list1)

for i in list1:
    dict1[i] = list1.count(i)

print(dict1)

fp.close()