# Prints the average, the top name and the skipped count. Run it on score.txt and confirm the output matches your hand values (19.0, Lugunica, 5).
# Handles a file with no valid lines with a clear message, not a crash. Make a file containing only broken lines, run it, and read the output.
# At least 4 asserts pass, including the empty-file case. Count them. I last saw the valid-path assert and the error-path test, which makes 2. Write the missing expected values by hand first. Candidates: a file with every line valid (skipped = 0), and a file where two names tie for the top score (does it follow the duplicates rule you decided?).
# README: what the tool does (1 to 2 sentences), how to run it, one example run, and its real output pasted from the terminal, not typed from memory.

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
    name_dict = {}
    scores = []
    with open(filename) as f:
        for line in f:
            split_lines = line.strip().split(',')
            if is_invalid(split_lines):
                skipped += 1
                continue
            name, score = split_lines
            score = int(score)
            if name in name_dict:
                # no duplicates
                skipped += 1
                continue
            name_dict[name] = score
            scores.append(score)
    if scores == []:
        raise ValueError("Invalid or blank file")
    total_score = 0
    for i in scores:
        total_score += i
    average = total_score / len(scores)
    sorted_name = sorted(name_dict.items(), key=lambda item:item[1], reverse=True)
    highest = sorted_name[0][0]

    return average, highest, skipped





try:
    score_val = read_file('score.txt')
    print("Hello, here is the infomation about your file")
    print(f"average score: {score_val[0]}")
    print(f"highest name: {score_val[1]}")
    print(f"No of skipped lines: {score_val[2]}")

except ValueError as e:
    print("Sorry, you submitted an invalid file")

try:
    nvl = read_file('no_valid_line.txt')
    print("Hello, here is the infomation about your file")
    print(f"average score: {nvl[0]}")
    print(f"highest name: {nvl[1]}")
    print(f"No of skipped lines: {nvl[2]}")

except ValueError as e:
    print("Sorry, you submitted an invalid file")




assert score_val == (19.0, 'Lugunica', 5), "assertion failed for score.txt file"
assert read_file('color.txt') == (17.0, 'black', 10), "assertion failed for color.txt file"
assert read_file('herox.txt') == (5.5, 'Nice', 8), "assertion failed for herox.txt file"
assert read_file('models.txt') == (22.5, 'claude', 8), "assertion failed for models.txt file"

try:
    read_file('no_valid_line.txt')
except ValueError as e:
    assert str(e) == "Invalid or blank file"
else:
    raise AssertionError("readfile failed to raise ValueError for blank file")


print("all test pass")
# stop: 17:44


# try:
#     print(read_file('score.txt'))
# print(read_file('color.txt'))