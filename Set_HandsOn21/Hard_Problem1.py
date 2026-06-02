words = eval(input())

groups = {}

for word in words:
    key = ''.join(sorted(word.replace(" ", "").lower()))
    
    if key not in groups:
        groups[key] = set()
    
    groups[key].add(word)

print(list(groups.values()))