# # file handling
# pass or fail using dictionary

fp = open("marks.txt", "r")

for line in fp:

    # skip comment or empty lines
    if line.startswith("#") or line.strip() == "":
        continue

    student = {}

    data = line.strip().split(",")

    student["roll"] = data[0]
    student["name"] = data[1]
    student["m1"] = int(data[2])
    student["m2"] = int(data[3])
    student["m3"] = int(data[4])

    print(student)

    if student["m1"] >= 35 and student["m2"] >= 35 and student["m3"] >= 35:
        print("Result : PASS")
    else:
        print("Result : FAIL")

    print("------------------")

fp.close()