#v1 prequisite for anime episode project


rows = [[1, "naruto", 220, "action"], [2, "bleach", 366, "action"]]

filename = 'test_w1.csv'


def append_row(filename, row):
    with open(filename, "a") as f:
        roww = ",".join(str(r) for r in row)

        f.write(f"{roww}\n")
    


def save_rows(filename, rows):
    with open(filename, "w") as f:
        for row in rows:
            print(row)
            new_row = ",".join(str(r) for r in row)
            f.write(f"{new_row}\n")


def load_rows(filename):
    rows = []
    with open(filename) as f:
        for line in f:
            line_split = line.strip().split(',')
            line_split[0] = int(line_split[0])
            line_split[2] = int(line_split[2])
            rows.append(line_split)

    return rows



save_rows(filename, rows)
assert load_rows(filename) == [[1, "naruto", 220, "action"], [2, "bleach", 366, "action"]], "save_rows failed to write files to the file"

save_rows(filename, [])
assert load_rows(filename) == [], "save_rows failed to overwrite empty list to the file"

append_row(filename, rows[0])
append_row(filename, rows[1])

assert  load_rows(filename) == [[1, "naruto", 220, "action"], [2, "bleach", 366, "action"]], "append_row failed to append(row[0]) and row [1]"

save_rows(filename, [[3, "to_be_hero_X", 7, "action"]])
assert load_rows(filename) == [[3, "to_be_hero_X", 7, "action"]], "save rows failed to write tbhx anime to the file"



print("ALL TEST PASS")

# start: 21:31
#stop: 21:36



# print(load_rows(filename))
# print(f"line is {line}")