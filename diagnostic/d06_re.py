best_city, best_temp = None, None
with open("temps.txt") as f:
    for line in f:
        city, temp = line.strip().split(",")
        temp = int(temp)
        if best_temp is None or temp > best_temp:
            best_city, best_temp = city, temp
print(best_city, best_temp)

lne = "    Lugunica, 78   "

print(lne)

striped_t = lne.strip()
print(striped_t)
t = lne.strip().split(',')
print(len(t))
print(lne.strip().split())

pl, tp = t

print(pl)
print(tp)