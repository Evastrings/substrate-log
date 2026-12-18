def next_id(rows):
    if not isinstance(rows, list):
        raise TypeError("rows must be a list") #rule 1
    if rows == []: # rule 2
        return 1
    ids = []

    for row in rows:
        ids.append(row[0]) # rule 4

    return max(ids) + 1 # rule 3 & 4


assert next_id([]) == 1, "next_id [] failed. rule 2" 
assert next_id([[1, 'kuranika', 12, 'rom-com'], [3, 'steins-gate', 23, 'psychological']]) == 4, "next id failed 1, 3, rule 3"
assert next_id([[5, 'rezero', 13, 'isekai'], [2, 'gotubun', 1, 'romcom']]) == 6, "next id failed 5, 2, rule 3 and 4"
assert next_id([[9, 'wotakoi', 8, 'otaku']]) == 10, "next id failed 9"



#rule 1
try:
    next_id(3)
except TypeError as e:
    assert str(e) == "rows must be a list"
else:
    raise AssertionError("next_id failed to raise TypeError")





print("ALL TEST PASS")
# start: 21:55
# stop: 22:20

# print(next_id([[4, "Dune"], [9, "Emma"]]))

# print(next_id([]))