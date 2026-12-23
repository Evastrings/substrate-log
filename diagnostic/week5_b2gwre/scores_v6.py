#RULES, line of code, named test
# 1. name,score lines and returns the average (not rounded), the top name and the number of skipped lines., return average, highest, skipped, test1_to_9()
#2 A valid line has exactly two comma-separated part, if len(line_list) != 2, def test1_to_9()
#3 a non-empty name, if line_list[0] == '', test1_to_9()
#4.  a whole-number score., try int(line_list[1]),  test1_to_9()
#5. Every other line, including a blank one, is skipped and counted, if is_invalid(split_line) skipped+=1 continue,  test1_to_9()
#6. No duplicates, A name counts once. The first valid line with it wins, and later ones are skipped and counted., if name in file_dict skipped+=1 continue, test1_to_9()
#7. If names tie for the top score, the one that appears first in the file wins., sorted_dict = sorted(file_dict.items(), key=lambda item:item[1], reverse=True), test1_to_9()
#8. A file with no valid line raises ValueError with a message., if scores == [], no_valid_line(), emptyfile()
#9. For a file with no valid line, or one that doesn't exist, the calling code prints a clear message and doesn't crash, labeled rule 9 blocks
def is_invalid(line_list):
    if len(line_list) != 2 or line_list[0] == '': #rule 2 and rule 3
        return True

    try:
        int(line_list[1]) #rule 4
    except ValueError:
        return True

    return False

def read_file(filename):
    skipped = 0
    file_dict = {}
    scores = []
    with open(filename) as f:
        for line in f:
            # print(line)
            split_line = line.strip().split(',')
            # print(split_line)
            if is_invalid(split_line):
                skipped += 1 #rule 5
                continue
            name, score = split_line
            score = int(score)

            if name in file_dict: #rule 6
                skipped += 1
                continue

            file_dict[name] = score
            scores.append(score)
            # print(name, score)
    if scores == []:
        raise ValueError("Your file was empty or had all broken lines") # rule 8
    total = 0
    for i in scores:
        total += i

    average = total / len(scores)
    sorted_dict = sorted(file_dict.items(), key=lambda item:item[1], reverse=True) #rule 7
    highest = sorted_dict[0][0]

    return average, highest, skipped # rule 1

# print(read_file('scores_v6.txt'))

try:
    sc = read_file('scores_v6.txt')
    print(
        "Here is a summary of your file\n"
        f"Average: {sc[0]}\n"
        f"Highest name: {sc[1]}\n"
        f"Skipped Lines: {sc[2]}\n"
    )
except FileNotFoundError:
    print("Sorry your file doesn't exist")

try:
    sc1 = read_file('all_broken_v2.txt')
    print(
        "Here is a summary of your file\n"
        f"Average: {sc1[0]}\n"
        f"Highest name: {sc1[1]}\n"
        f"Skipped Lines: {sc1[2]}\n"
    )
except ValueError: #rule 9
    print("Sorry your file had all broken lines")

try:
    sc2 = read_file('empty.txt')
    print(
        "Here is a summary of your file\n"
        f"Average: {sc2[0]}\n"
        f"Highest name: {sc2[1]}\n"
        f"Skipped Lines: {sc2[2]}\n"
    )
except ValueError: #rule 9
    print("Sorry your file was empty")

try:
    scc = read_file('scores_v66.txt')
    print(
        "Here is a summary of your file\n"
        f"Average: {scc[0]}\n"
        f"Highest name: {scc[1]}\n"
        f"Skipped Lines: {scc[2]}\n"
    )
except FileNotFoundError: # rule 9
    print("Sorry your file doesn't exist")



def test1_to_9():
    assert read_file('scores_v6.txt') == (81.0, 'remi', 7), "readfile failed to read scores_v6.txt"

def no_valid_line():
    try:
        read_file('all_broken_v2.txt')
    except ValueError as e:
        assert str(e) == "Your file was empty or had all broken lines"
    else:
        raise AssertionError("read_file function failed to raise ValueError for all broken lines")

def emptyfile():
    try:
        read_file('empty.txt')
    except ValueError as e:
        assert str(e) == "Your file was empty or had all broken lines"
    else:
        raise AssertionError("read_file function failed to raise ValueError for empty file")

test1_to_9()
no_valid_line()
emptyfile()

print("ALL TEST PASS")