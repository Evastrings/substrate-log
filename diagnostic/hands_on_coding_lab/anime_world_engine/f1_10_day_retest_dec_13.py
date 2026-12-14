import math

def mix_light(c1, c2):
    return tuple(min(255, (a1 + a2)) for a1, a2 in zip(c1, c2))

def mix_pigment(c1, c2):
    return tuple(round((a1 * a2) / 255) for a1, a2 in zip(c1, c2)) #rounds to an int because rgb chanels only contain whole numbers from 0-255

def color_close(c1, c2):
    return all(math.isclose(a1, a2, abs_tol=1e-6) for a1, a2 in zip(c1, c2))

red = (255, 0, 0)
green = (0, 255, 0)
blue = (0, 0, 255)

cyan = (0, 255, 255)
yellow = (255, 255, 0)
magenta = (255, 0, 255)

white = (255, 255, 255)
black = (0, 0, 0)


color_1 = (180, 90, 20)
color_2 = (100, 200, 30)

color_3 = (200, 128, 64)
color_4 = (200, 255, 128)


assert color_close(mix_light(color_1, color_2), (255, 255, 50)), "mix_light color1 and color2 failed"
assert color_close(mix_pigment(color_3, color_4), (157, 128, 32)), "mix_pigment color3 and color4 failed"

assert color_close(mix_light(cyan, red), white), "mix_light cyan and red failed to give white"
assert color_close(mix_pigment(cyan, red), black), "mix_pigment cyan and red failed to give black"

assert color_close(mix_light(yellow, black), yellow), "Identity test failed for mix_light yellow and black"
assert color_close(mix_pigment(yellow, white), yellow), "identity test failed for mix_pigment yellow and white"

print("ALL TEST PASS")