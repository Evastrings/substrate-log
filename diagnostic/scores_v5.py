def is_invalid_line(line_list):
    if len(line_list) != 2 or line_list[0] == '': # rule 1, 2, 3, 4, 
        return True
    try:
        int(line_list[1]) #rule 7
    except ValueError:
        return True
    return False

def read_file(filename):
    skipped = 0
    file_dict = {}
    scores = []
    with open(filename) as f:
        for line in f:
            split_line = line.strip().split(',')
            if is_invalid_line(split_line):
                skipped += 1
                continue
            name, score = split_line
            score = int(score)
            if name in file_dict: #rule 5
                skipped += 1
                continue
            file_dict[name] = score
            scores.append(score)
    if scores == []: # rule 1b 
        raise ValueError("Sorry your file was blank or empty")
    total = 0
    for i in scores:
        total += i
    average = total / len(scores)
    sorted_dict = sorted(file_dict.items(), key=lambda item:item[1], reverse=True) #rule 8
    highest = sorted_dict[0][0]

    return average, highest, skipped


try:
    score_v5 = read_file('scores_v5.txt')
    print("Here is a summary of your file")
    print(f"average: {score_v5[0]}\nhighest name: {score_v5[1]}\nskipped lines:{score_v5[2]}")
except ValueError:
    print("Sorry, your file was blank or empty")

try:
    score_1 = read_file('all_broken.txt')
    print("Here is a summary of your file")
    print(f"average: {score_1[0]}\nhighest name: {score_1[1]}\nskipped lines:{score_1[2]}")
except ValueError:
    print("Sorry, your file had all lines broken")

try:
    score_2 = read_file('blank.txt')
    print("Here is a summary of your file")
    print(f"average: {score_2[0]}\nhighest name: {score_2[1]}\nskipped lines:{score_2[2]}")
except ValueError:
    print("Sorry, your file was blank")

try:
    score_3 = read_file('does_not_exist.txt') #rule 6
    print("Here is a summary of your file")
    print(f"average: {score_3[0]}\nhighest name: {score_3[1]}\nskipped lines:{score_3[2]}")
except FileNotFoundError:
    print("Sorry, your file does not exist")


# ASSERTION BLOCK

def test_rule_1_2_3_4_5_7_8():
    assert read_file('scores_v5.txt') == (78.0, 'tobi', 7), "read_file failed to read score_v5.txt"

def test_rule_9():
    try:
        read_file('all_broken.txt')
    except ValueError as e:
        assert str(e) == "Sorry your file was blank or empty"
    else:
        raise AssertionError("ValueError was not raised for broken file")

def test_rule_9b():
    try:
        read_file('blank.txt')
    except ValueError as e:
        assert str(e) == "Sorry your file was blank or empty"
    else:
        raise AssertionError("ValueError was not raised for blank file")

test_rule_1_2_3_4_5_7_8()
test_rule_9()
test_rule_9b()

print("ALL TEST PASS")

# start 13:44
# stop 13:54