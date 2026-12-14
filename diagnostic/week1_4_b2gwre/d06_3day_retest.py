# start 8:10 am

# ada,90
# bo,
# cy,abc
# dee,85
# ada,40
# eve, 72

# fin,100,3
# gus,100





# Before any code: by hand on paper, work out the expected average, top name and skipped count for this file under your rules.


# A function that takes a filename and returns (average, top name, skipped count). If no line is valid, it raises ValueError with a message.
# Calling code that catches the ValueError and a missing file, each with a clear message. No crash.
# Asserts: values for scores_v2.txt (from step 2), plus a raise test on an all-broken file using try / exact str(e) / else.
# Rule 10: before you write each check, trace it by hand. Can it ever be true here? Does another check already catch it?
# Run it, then paste the code and its output together


# start 16:15

# A comment block at the top listing your rules: repeated name, tie, blank line (does it count as skipped?), extra fields.
# RULEs: 
# 1- doesn't accept duplicate names
# 2 - doesn't accept floats
# 3 - doeesn't accept empty names 
# 4 - raises Value errors for blank files
# 5 - raise FileNotFound errors if file doesn't exist
# 6 - skips blank lines
# 7 - skips lines with extra fields
# 8 - returns the name that comes first in the order it was in the file
#average = 86.75, highest = gus, skipped = 5
def is_invalid_line(line_list):
    if len(line_list) != 2 or line_list[0] == '':
        return True
    try:
        int(line_list[1])
    except ValueError:
        return True

    return False

def file_reader(filename):

    skipped = 0
    file_dict = {}
    file_scores = []
    with open(filename) as f:
        for line in f:
            split_file = line.strip().split(',')
            if is_invalid_line(split_file):
                skipped += 1
                continue
            name, score = split_file
            score = int(score)
            if name in file_dict:
                skipped += 1
                continue
            file_dict[name] = score
            file_scores.append(score)

    if file_scores == []:
        raise ValueError("Invalid or empty file")
    total = 0
    for i in file_scores:
        total += i
    average = total / len(file_scores)
    sorted_file = sorted(file_dict.items(), key=lambda item:item[1], reverse=True)
    highest = sorted_file[0][0]

    return average, highest, skipped

try:
    score_val = file_reader('score_v2.txt')
    print("Here is infomation about your file")
    print(f"average: {score_val[0]}")
    print(f"Highest name: {score_val[1]}")
    print(f"skipped lines: {score_val[2]}")
except ValueError:
    print("Sorry, your file was invalid or blank")

try:
    score_val2 = file_reader('no_valid_line.txt')
    print("Here is infomation about your file")
    print(f"average: {score_val2[0]}")
    print(f"Highest name: {score_val2[1]}")
    print(f"skipped lines: {score_val2[2]}")
except ValueError:
    print("Sorry, your file was invalid or blank")

try:
    score_val3 = file_reader('all_broken.txt')
    print("Here is infomation about your file")
    print(f"average: {score_val3[0]}")
    print(f"Highest name: {score_val3[1]}")
    print(f"skipped lines: {score_val3[2]}")
except ValueError:
    print("Sorry, your file was invalid or blank")

try:
    score_val4 = file_reader('all_brok.txt')
    print("Here is infomation about your file")
    print(f"average: {score_val4[0]}")
    print(f"Highest name: {score_val4[1]}")
    print(f"skipped lines: {score_val4[2]}")
except FileNotFoundError:
    print("Sorry, your file doesn't exist")

#ASSERRTION BLOCKs
assert file_reader('score_v2.txt') == (86.75, 'gus', 5), "file_reader failed to read score_v2.txt"
assert file_reader('tie.txt') == (90.0, 'yo', 3), "file_reader failed to read tie.txt"


try:
    file_reader('no_valid_line.txt')
except ValueError as e:
    assert str(e) == "Invalid or empty file"
else:
    raise AssertionError("file reader failed to raise ValueError for empty file")


try:
    file_reader('all_broken.txt')
except ValueError as e:
    assert str(e) == "Invalid or empty file"
else:
    raise AssertionError("file reader failed to raise ValueError for broken.txt file")



print("ALL TEST PASS")

# stop: 16:29



    
