# Block 1, part A: F1 3-day cold re-test (closed-book, 25 min cap)

# No notes, no old code, no lookups. Colors are RGB tuples, 0 to 255.

# Write mix_light(c1, c2) and mix_pigment(c1, c2) from memory. Put a comment at the top giving your rule for non-whole results (keep floats or round).
# Write at least 6 asserts. Write each expected value by hand before you type the assert. They must include:
# the identity for each function (which color changes nothing?)
# one light mix that hits the cap: (200, 100, 0) + (100, 100, 0)
# pigment: cyan (0, 255, 255) × yellow (255, 255, 0)
# pigment with partial channels: (255, 128, 0) × (128, 255, 255)
# Run it and paste the code with its output.
# New pair, written explanation (2 to 4 sentences). Magenta (255, 0, 255) and green (0, 255, 0): give what each model returns, and explain why one gives black and the other white. Name the channels

# start: 12:34
import math

def mix_light(c1, c2):
    #round floats to 2 d.
    return tuple(min(255, round(a1 + a2, 2)) for a1, a2 in zip(c1, c2))

def mix_pigment(c1, c2):
    # round floats to 2 dp
    return tuple(round((a1 * a2) / 255, 2) for a1, a2 in zip(c1, c2))

def col_close(col1, col2):
    return all(math.isclose(test1, test2, abs_tol=1e-6) for test1, test2 in zip(col1, col2))

red = (255, 0, 0)
green = (0, 255, 0)
blue = (0, 0, 255)

yellow = (255, 255, 0)
cyan = (0, 255, 255)
magenta = (255, 0, 255)

black = (0, 0, 0)
white = (255, 255, 255)

test_col1 = (200, 100, 0)
test_col2 = (100, 100, 0)

pc1 = (255, 128, 0)
pc2 = (128, 255, 255)


assert col_close(mix_light(red, green), yellow), "mixing red and green failed to give yellow"
assert col_close(mix_light(red, blue), magenta), "mixing red and blue failed to give magenta"
assert col_close(mix_light(blue, green), cyan), "mixing blue and green failed to give cyan"

assert col_close(mix_light(cyan, yellow), white), "mixing cyan and yellow failed to give white"
assert col_close(mix_pigment(cyan, yellow), green), "mix_pigment cyan and yellow failed to give green"

assert col_close(mix_light(test_col1, test_col2), (255, 200, 0)), "mixing test1 and test2 failed"


assert col_close(mix_pigment(red, blue), black), "mixing red and blue failed to give black" # model output is black, while real paint is purple
assert col_close(mix_pigment(red, magenta), red), "mixing red and magenta failed to give red"# model output is red because on the numbers in the red channels doesn't get wiped to 0, while reaal paint is reddish purple


assert col_close(mix_pigment(pc1, pc2), (128, 128, 0)), "mixing pc1 and pc2 failed"

#identity assert
assert col_close(mix_light(black, red), red), "mix_light black and red failed to give red"
assert col_close(mix_light(black, blue), blue), "mix_light black and blue failed to give blue"
assert col_close(mix_light(black, green), green), "mix_light black and green failed to give green"

assert col_close(mix_pigment(white, red), red), "mix_pigment white and red failed to give red"
assert col_close(mix_pigment(white, blue), blue), "mix_pigment white and blue failed to give blue"
assert col_close(mix_pigment(white, green), green), "mix_pigment white and green failed to give green"


assert col_close(mix_light(magenta, green), white), "mix_light failed to give white for magenta and green" #in this model, adding the color values channel by channel gives 255, so adding magenta and green gives white
assert col_close(mix_pigment(magenta, green), black), "mix_pigment failed to give black for magenta and green" # in this model, the unfilled channel in each color gets wiped to 0, so it gives black
# magenta as 0 in its green channel, while green has 0 in its red and blue channel, each channel gets multiplied by 0 which wipes out every channel

print("ALL TEST PASS")

# stop 12:59