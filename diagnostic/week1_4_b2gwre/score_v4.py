# start 18:25

# RULES: 
# format 
#no, rule, test, code, expected output
#1 No blank lines, if len(line_list) != 2, is_invalid(['']), True (it doesn't bother trying the second condition since len(['']) != 2 is True), main assert line 87
#2 No floats, doesn't accept string as score, , try: int(line_list[1]) except returns True, is_invalid(['mei', '72.5']), True, main assert line 87
#3 doesn't accept extra values, ensures only name, score, if len(line_list) != 2, is_invalid(['sam','64','extra']), is_invalid returns True, main assert line 87
#4 doesn't accept empty name, if line_list[0] == '', line_list = [, 60], if line_list[0] == '', returns True, main assert line 87
#5 no duplicates, accepts only the first version, other types with the same names are skipped, if name in file dict: continue, skipped += 1, if name in file_dict: skipped += 1, continue, line 38-40
#6 in case of a tie, it returns which name came first in the original order, sorted(dictionary), gives the same dictionary order if there's a tie, ;line 51
#7 raises Value error for blank file or broken lines, if scores == [], expect a raised ValueError("Invalid or empty file")
#8 prints a friendly message to the user by catching file not found error for files that doesn't exist to the user, except FileNotFound: print("sorry your file doesn't exist"), calling code block 4, run output line 4


def is_invalid(line_list):
    if len(line_list) != 2 or line_list[0] == '':
        return True
    try:
        int(line_list[1])
    except ValueError:
        return True
    return False

def read_file(filename):
    skipped = 0
    file_dict = {}
    scores = []
    with open(filename) as f:
        for line in f:
            line_split = line.strip().split(',')
            if is_invalid(line_split):
                skipped += 1
                continue
            name, score = line_split
            score = int(score)

            if name in file_dict:
                skipped += 1
                continue
            file_dict[name] = score
            scores.append(score)

    total = 0
    if scores == []:
        raise ValueError("Invalid or empty file")
    for score in scores:
        total += score
    average = total / len(scores)

    sorted_dict = sorted(file_dict.items(), key=lambda item:item[1], reverse=True)
    highest = sorted_dict[0][0]

    return average, highest, skipped

try:
    v1 = read_file('scores_v4.txt')
    print("Here is a summary of your file")
    print(f"average-> {v1[0]}\nhighest name-> {v1[1]}\nskipped lines-> {v1[2]}")
except ValueError:
    print("Sorry your file was blank or invalid")

try:
    v2 = read_file('all_broken.txt')
    print("Here is a summary of your file")
    print(f"average-> {v2[0]}\nhighest name-> {v2[1]}\nskipped lines-> {v2[2]}")
except ValueError:
    print("Sorry your file was blank or invalid")

try:
    v3 = read_file('no_valid_line.txt')
    print("Here is a summary of your file")
    print(f"average-> {v3[0]}\nhighest name-> {v3[1]}\nskipped lines-> {v3[2]}")
except ValueError:
    print("Sorry your file was blank or invalid")

try:
    v4 = read_file('no_name.txt')
    print("Here is a summary of your file")
    print(f"average-> {v4[0]}\nhighest name-> {v4[1]}\nskipped lines-> {v4[2]}")
except FileNotFoundError:
    print("Sorry your file does not exist")


# ASSERT BLOCK 

assert read_file('scores_v4.txt') == (75, 'kai', 6), "readfile failed to read score_v4.txt"

try:
    read_file('all_broken.txt')
except ValueError as e:
    assert str(e) == "Invalid or empty file"
else:
    raise AssertionError("read_file failed to raise Value error for all broken file")

try:
    read_file('no_valid_line.txt')
except ValueError as e:
    assert str(e) == "Invalid or empty file"
else:
    raise AssertionError("read_file failed to raise Value error for empty file")

print("ALL TEST PASS")
# stop 18:30