# D06 cold re-run (30 min cap, blank file, no lookups). The spec: a file of name,score lines, some of them broken. Print the average and the name with the highest score, and report how many lines were skipped. It must not crash. From your 11-25 notes:
# return the name, not the score
# write a rules comment first (empty names, floats, duplicates, and whether a duplicate counts as skipped)
# write at least two asserts, including the no-valid-lines case
# write calling code that catches the error and prints a message
# remove the debug prints
# run it, and paste the code plus the actual output


# START 16:19
def is_invalid_line(line_list):
    """
    is invalid function doesn't allow for empty names,
    it doesn't allow for floats,
    it doesn't allow of lists with more than or less than 2 properties
    """
    if len(line_list) != 2 or line_list[0] == '': # doesn't allow empty names
        return True

    try:
        int(line_list[1])
    except ValueError:
        return True


    return False

def file_reader(filename):
    """
    returns the average, city with highest score and the number of skipped lines
    duplicates are not allowed and are counted as part of the skipped lines
    """
    file_dict = {}
    file_score = []
    skipped = 0
    with open(filename) as f:
        for line in f:
            if ',' not in line:
                skipped += 1
                continue
            line_list = line.strip().split(',')
            if is_invalid_line(line_list):
                skipped += 1
                continue
            name, score = line.strip().split(',')
            score = int(score)
            if name in file_dict: # doesn't allow duplicate names 
                skipped += 1 # duplicates also counts as skipped
                continue
            file_dict[name] = score
            file_score.append(score)

        sorted_file = sorted(file_dict.items(), key=lambda item:item[1], reverse=True)
        if file_score == []:
            raise ValueError("all lines were broken or empty file")
        highest_city = sorted_file[0][0]
        score_total = 0
        for sc in file_score:
            score_total += sc

        average = score_total / len(file_score)

        return average, highest_city, skipped

try:
    result = file_reader('score.txt')
    print(f"average: {result[0]}")
    print(f"City with highest score: {result[1]}")
    print(f"skipped lines: {result[2]}")
    
except ValueError as e:
    print("Sorry, Invalid files")


try:
    file_reader('no_valid_line.txt')
except ValueError as e:
    print("Sorry, Invalid files")



assert file_reader('score.txt') == (19.0, 'Lugunica', 5), "assertion failed"

try:
    file_reader('no_valid_line.txt')
except ValueError as e:
    assert str(e) == "all lines were broken or empty file"
else:
    raise AssertionError("file_reader function failed to raise ValueError for an invalid file")
print("ALL TEST PASS")
#stop 16:34










# # recieves only textfiles with the extension included
#     if not isinstance(filename, str):
#         raise TypeError("filename must be a string")
#     if '.' not in filename:
#         raise ValueError("filename has no extension")
#     filename_test = filename.split('.')
#     if filename_test[1] != 'txt':
#         raise ValueError("Invalid text file")