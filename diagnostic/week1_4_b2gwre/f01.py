#start 9:01
def mix_light(c1, c2):
    return tuple(min(255, a + b) for a, b in zip(c1, c2))


import math


def mix_pigment(c1, c2):
    return tuple((a * b) / 255 for a, b in zip(c1, c2))

def color_close(c1, c2):
    return all(math.isclose(x, y, abs_tol=1e-6) for x, y in zip(c1, c2))

yellow = (255, 255, 0)
cyan = (0, 255, 255)
blue = (0, 0, 255)
black = (0, 0, 0)
green = (0, 255, 0)
red = (255, 0, 0)
white = (255, 255, 255)
magenta = (255, 0, 255)


# Before running anything, write your predicted result on paper for each of these:
# red + blue as light: Red + Blue as light gives Magenta color = (255, 0, 255) remark: Right
# red × blue as pigment: Red + Blue as pigment gives color Purple = probably the same code asmagenta code (255, 0, 255) remark: wrong, both colors have 2 channels not filled[they're are 0], so they get reduced to black 
# white (255, 255, 255) × any color as pigment it gives a lighter version of that color, balck + white = grey[the ratio of clors matter too], white + red = pink: remark Wrong, mix_pigment gives the same color for adding white because it muiltpiles by 255[white] and divides by the same 255, so it ends up cancleing one another leaving the original color
# white + any color as light: white + any color as light would give the same color. remark: wrong because the mix_light function caps each channel at 255, so adding white to any color would be white

assert color_close(mix_pigment(cyan, yellow), green), "mix_pigment failed cyan and yellow"
assert color_close(mix_pigment(blue, yellow), black), "mix_pigment failed blue and yellow"
assert color_close(mix_light(red, blue), magenta), "mix_light failed for red and blue"
assert color_close(mix_pigment(red, blue), black), "mix_pigment failed for red and blue" # model: black; real paint: purple
assert color_close(mix_light(white, blue), white), "mix_light failed for white and blue"
assert color_close(mix_light(white, red), white), "mix_light failed for white and red"
assert color_close(mix_light(white, cyan), white), "mix_light failed for white and cyan"
assert color_close(mix_pigment(white, red), red), "mix_pigment failed for white and red" # model: red (white is the identity for multiply)
assert color_close(mix_pigment(red, yellow), red), "mix_pigment failed for red and yellow"


print("ALL TEST PASS")


# Task 3: one sentence on what you actually observed mixing in watercolor and on a screen. 

# When I mixed red and blue watercolors I got purple, but my multiply model gives black, because the zero in the unfilled channels wipes that channel to 0 after multiplication.
# When I mixed red and yellow watercolors I got orange, but my multiply model gives red, because both colors had the red channel filled, while the unfilled channels in each color gets wiped to 0 after multiplication.
# When I mixed blue and yellow watercolors I got green, but my multiply model gives black, because the zero in the unfilled channels wipes that channel to 0 after multiplication.
# stop 9:11


# Then three sentences on where the model matches it and where it fails. 
# You've covered the model side. Write the real-paint side yourself.

# in real life mixing in water color/paint almost works like the case of light, it adds both colors in the channel, but on screen, it fails for pure primary & secondary colors
# the model matches it for colors with all 3 channels filled, and failes where there's a color that doesn't have the chanel
# in cases where they both have the same channel, the one with greater channel value is lost
# 




# l
# # # print(mix_pigment(cyan, yellow))
# print(mix_light(white, blue))
# print(mix_light(red, yellow))
# print(mix_pigment(red, yellow))
# print(f"{mix_light((255, 255, 0), (0, 255, 255))}")   # red + green light -> (255, 255, 255), white