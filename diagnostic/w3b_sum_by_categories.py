test_pairs = [("rent", 20), ("food", 30), ("bus", 12), ("food", 5), ("bus", 23), ("gym", 9)]
test_pairs_2 = [("soap",18), ("tea",12), ("data",30), ("gym",5), ("tea",18)]
t1 = [("water", -4), ("water", 20), ("drink", 28)]
t2 = [("water", 0), ("water", 20), ("drink", 28)]
t3 = [("rent", "7"), ("food", 30), ("bus", 12), ("food", 5), ("bus", 23), ("gym", 9)]
t4 = [("rent", 20), ("food", 30), ("bus", 12), ("food", 5), ("bus", 2.5), ("gym", 9)]
t5 = [("water", 30), ("water", 20), (20, 400), ("drink", 28)]
empty_list = []

def sum_by_category(pairs):
    for pair in pairs:
        if not isinstance(pair[0], str):
            raise TypeError("category must be a string")
        if not isinstance(pair[1], int):
            raise TypeError("amount must be an int")
        if pair[1] <= 0:
            raise ValueError("amount must be whole number above 0")

    category_dict = {}
    result = []

    for pair in pairs:
        category_dict[pair[0]] = category_dict.get(pair[0], 0) + pair[1]
    for sum_pair in category_dict.items():
        result.append(sum_pair)

    alphabetical_sort = sorted(result)

    sorted_result = sorted(alphabetical_sort, key=lambda item: item[1], reverse=True)

    return sorted_result

def test_rule1():
    assert sum_by_category(empty_list) == [], "emptylisit failed to give []"

def test_rule2_3():
    assert sum_by_category(test_pairs) == [("bus", 35), ("food", 35), ("rent", 20), ("gym", 9)], "test_pairs failed"

def test_pair_2_rule_2_3():
    assert sum_by_category(test_pairs_2) == [('data', 30), ('tea', 30), ('soap', 18), ('gym', 5)], "test_pairs_2 failed"

def test_rule_2():
    try:
        sum_by_category(t1)
    except ValueError as e:
        assert str(e) == "amount must be whole number above 0"
    else:
        raise AssertionError("sum_by_category failed to raise ValueError for negative amount")
    
    try:
        sum_by_category(t2)
    except ValueError as e:
        assert str(e) == "amount must be whole number above 0"
    else:
        raise AssertionError("sum_by_category failed to raise ValueError for negative amount")

def test_rule_3():
    try:
        sum_by_category(t3)
    except TypeError as e:
        assert str(e) == "amount must be an int"
    else:
        raise AssertionError("sum_by_category failed to raise TypeError for string")
    
    try:
        sum_by_category(t4)
    except TypeError as e:
        assert str(e) == "amount must be an int"
    else:
        raise AssertionError("sum_by_category failed to raise TypeError for float")

def test_rule_4():
    try:
        sum_by_category(t5)
    except TypeError as e:
        assert str(e) == "category must be a string"
    else:
        raise AssertionError("sum_by_category failed to raise TypeError for int category")

test_rule1()
test_rule2_3()
test_pair_2_rule_2_3()
test_rule_2()
test_rule_3()
test_rule_4()

print("ALL TEST PASS")
# start 11:21
# stop 11:46

# completed the asserts at 14:42



# print(sum_by_category(test_pairs))
# # 0, −4, 2.5, "7"
# print(sum_by_category(empty_list))


# print(sorted([("bus", 35), ("food", 35), ("rent", 20), ("gym", 9)]))

# print(sorted([("rent", 20), ("food", 35), ("bus", 35), ("gym", 9)]))