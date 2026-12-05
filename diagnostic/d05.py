# """Fizzbuzz from 1 to 50"""

# for i in range(1, 51):
#     if i % 3 == 0 and i % 5 == 0:
#         print("FizzBuzz")
#     elif i % 5 == 0:
#         print("Buzz")

#     elif i % 3 == 0:
#         print("Fizz")
#     else:
#         print(i)

fizzbuzz_dict = {
    3: "Fizz",
    5: "Buzz",
    7: "Bang"
}


# for i in range(1, 51):
#     output = ""
#     for key in fizzbuzz_dict:
#         if i % key == 0:
#             output += fizzbuzz_dict[key]

#     if output == "":
#         print(i)
#     else:
#         print(output)

def fizzbuzz(rules):
    for i in range(1, 106):
        output = ""
        for key in rules:
            if i % key == 0:
                output += rules[key]

        if output == "":
            print(i)
        else:
            print(output)

fizzbuzz(fizzbuzz_dict)