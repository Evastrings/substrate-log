# Print the average and the name with the highest score.
# The program must not crash, and it must report how many lines it skipped.
# Include one odd case, such as a file with no valid lines, and at least one test.

# START 18:24
def is_invalid_line(line):
    
    if len(line) != 2:
        return True
    #Empty string and floats are invalid
    if line[0] == '':
        return True
    if '.' in line[1]:
        return True
    try:
        int(line[1])
    except ValueError:
        return True

    return False


def read_textfile(text_file):
    if not isinstance(text_file, str):
        raise TypeError("Invalid string")
    name_split = text_file.split('.')
    if name_split[-1] != 'txt':
        raise ValueError("Invalid file name")

    score_list = []
    score_dict = {}
    skipped_lines = 0
    with open(text_file) as f:
        for line in f:
            if "," not in line:
                skipped_lines += 1
                continue
            split_line = line.strip().split(',')
            if is_invalid_line(split_line):
                skipped_lines += 1
                continue
            name, score = line.strip().split(',')
            score = int(score)
            if name in score_dict:
                continue #Doesn't allow duplicate cities
            score_list.append(score)
            score_dict[name] = score
    if len(score_list) == 0:
        raise ValueError("file has bad lines or is empty")
    sorted_dict = sorted(score_dict.items(), key=lambda item:item[1], reverse=True)
    highest_score = sorted_dict[0][1]

    count = 0
    for score in score_list:
        count += score
    average = count / len(score_list)

    return average, highest_score[0][0], skipped_lines


# STOP 18:39