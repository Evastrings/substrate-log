# Print the average and the name with the highest score.
# The program must not crash, and it must report how many lines it skipped.
# Include one odd case, such as a file with no valid lines, and at least one test.

# START 17:38
def is_invalid_line(line):
    if line == '\n' or len(line) != 2:
        return True
    if not isinstance(line[0], str):
        return True
    try:
        int(line[1])
    except ValueError:
        return True



score_list = []
score_dict = {}
skipped_lines = 0
with open('score.txt') as f:
    for line in f:
        print(line)
        if "," not in line:
            skipped_lines += 1
            continue
        split_line = line.strip().split(',')
        if is_invalid_line(split_line):
            skipped_lines += 1
            continue
        name, score = line.strip().split(',')
        score = int(score)
        score_list.append(score)
        score_dict[name] = score

sorted_dict = sorted(score_dict.items(), key=lambda item:item[1], reverse=True)
highest_score = sorted_dict[0][1]
print(sorted_dict)

count = 0
for score in score_list:
    count += score

average = count / len(score_list)

print(f"Numbers of lines skipped is {skipped_lines}")

# STOP 18:08