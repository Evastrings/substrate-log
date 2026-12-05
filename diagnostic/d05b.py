""" passing fizzbuzz as a dictionary"""

my_dict = {
    3: "Fizz",
    5: "Buzz"
}

def fizzbuzz(fizz_dict):
    for i in range(1, 51):
        output = ""
        for key, val in fizz_dict.items():
            if i % key == 0:
                output += val
        if output == "":
            print(i)
        else:
            print(output)

fizzbuzz(my_dict)