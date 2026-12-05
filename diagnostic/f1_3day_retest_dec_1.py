import math
# rounds of colors to 2 dp 

def mix_light(c1, c2):
    return tuple(min(255, (a1 + a2)) for a1, a2 in zip(c1, c2))

def mix_pigment(c1, c2):
    return tuple(round((a1 * a2) / 255) for a1, a2 in zip(c1, c2))

def color_close(c1, c2):
    return all(math.isclose(a1, a2, abs_tol=1e-6) for a1, a2 in zip(c1, c2))

red = (255, 0, 0)
blue = (0, 0, 255)
green = (0, 255, 0)

black = (0, 0, 0)
white = (255, 255, 255)

cyan = (0, 255, 255)
yellow = (255, 255, 0)
magenta = (255, 0, 255)

color1 = (200, 100, 50)
color2 = (100, 200, 10)
color3 = (128, 255, 0)

#IDENTITY
assert color_close(mix_light(red, black), red), "assert failed identity test for light; red"
assert color_close(mix_light(blue, black), blue), "assert failed identity test for light; blue"
assert color_close(mix_light(cyan, black), cyan), "assert failed identity test for light; cyan"

assert color_close(mix_pigment(yellow, white), yellow), "assert failed identity test for pigment; yellow"
assert color_close(mix_pigment(magenta, white), magenta), "assert failed identity test for pigment; magenta"
assert color_close(mix_pigment(green, white), green), "assert failed identity test for pigment; green"

assert color_close(mix_pigment(cyan, yellow), green), "mix_pigment failed to produce green for cyan and yellow"

assert color_close(mix_light(color1, color2), (255, 255, 60)), "mix_light failed to add color 1 and color 2"
assert color_close(mix_pigment(color1, color3), (100, 100.00, 0)), "mix_pigment failed to multiply color 1 and color 3"

assert color_close(mix_light(yellow, magenta), white), "mix_light failed to produce white for yellow and magenta"
assert color_close(mix_pigment(yellow, magenta), red), "mix_pigment failed to produce red for yellow and magenta"


print("ALL TEST PASS")