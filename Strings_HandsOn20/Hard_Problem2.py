s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

result = ""

min_len = min(len(s1), len(s2))

for i in range(min_len):
    result += s1[i]
    result += s2[-(i + 1)]

if len(s1) > min_len:
    result += s1[min_len:]

if len(s2) > min_len:
    result += s2[:len(s2)-min_len]

print("Mixed String:", result)