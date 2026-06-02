sets = eval(input())

common = sets[0]

for s in sets[1:]:
    common = common.intersection(s)

print(len(common))