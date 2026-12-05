# start 21:03

# rules
#1. accepts no duplicates and skips over the line which is counted
#2. raises Value error for empty file/broken lines
#3. handlles tie by return the which ever comes first in the order
#4. does not accept float, just integers
# 5.does not accepts line with more than 2 elements, it skipps over them
# 6. Raise file not found error if file not found
# 7. it skips blank lines
#8. skipps over empty names


def is_invslid_line(line_list):
    if len(line_list) != 2 or line_list[0] == '':
        return True

    try:
        int(line_list[1])
    except ValueError:
        return True

    return False

def readfile(filename):
    file_dict = {}
    scores_list = []
    skipped = 0
    with open(filename) as f:
        for line in f:
            line_split = line.strip().split(",")
            if is_invslid_line(line_split):
                skipped += 1
                continue
            name, score = line_split
            score = int(score)

            file_dict[name] = score
            scores_list.append(score)
    total = 0
    if scores_list == []:
        raise ValueError("all lines broken or invalid file")
    for i in scores_list:
        total += i

    average = total / len(scores_list)
    sorted_dict = sorted(file_dict.items(), key=lambda item:item[1], reverse=True)

    highest_name = sorted_dict[0][0]

    return average, highest_name, skipped

print(readfile('score_v3.txt'))
# worked: average = 82.6[(72+88+95+88+70 )/ 5], 6, mika



try:
    score_val = readfile('score_v3.txt')
    print("Here is infomation about your file")
    print(f"average: {score_val[0]}")
    print(f"Highest name: {score_val[1]}")
    print(f"skipped lines: {score_val[2]}")
except ValueError:
    print("Sorry, your file was invalid or blank")

try:
    score_vl1 = readfile('no_valid_line.txt')
    print("Here is infomation about your file")
    print(f"average: {score_vl1[0]}")
    print(f"Highest name: {score_vl1[1]}")
    print(f"skipped lines: {score_val[2]}")
except ValueError:
    print("Sorry, your file was invalid or blank")

try:
    score_l = readfile('all_broken.txt')
    print("Here is infomation about your file")
    print(f"average: {score_l[0]}")
    print(f"Highest name: {score_l[1]}")
    print(f"skipped lines: {score_l[2]}")
except ValueError:
    print("Sorry, your file was invalid or blank")

try:
    score_l = readfile('all_broken.txt')
    print("Here is infomation about your file")
    print(f"average: {score_l[0]}")
    print(f"Highest name: {score_l[1]}")
    print(f"skipped lines: {score_l[2]}")
except ValueError:
    print("Sorry, your file was invalid or blank")

try:
    score_val4 = readfile('all_brok.txt')
    print("Here is some info about your file")
    print(f"average: {score_val4[0]}")
    print(f"Highest name: {score_val4[1]}")
    print(f"skipped lines: {score_val4[2]}")
except FileNotFoundError:
    print("Sorry, your file doesn't exist")


assert readfile('score_v3.txt') == (82.6, 'mika', 6), "readfile failed to read score_v3.txt"
try:
    readfile('all_broken.txt')
except ValueError as e:
    assert str(e) == "all lines broken or invalid file"
else:
    raise AssertionError("readfile failed to raise ValueError")

try:
    readfile('no_valid_line.txt')
except ValueError as e:
    assert str(e) == "all lines broken or invalid file"
else:
    raise AssertionError("readfile failed to raise ValueError")



print("ALL TEST PASS")

# stop 21:28