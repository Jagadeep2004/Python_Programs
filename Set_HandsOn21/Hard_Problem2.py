from itertools import combinations

input_set = eval(input())
target_sum = int(input())

nums = list(input_set)

result = []

for r in range(1, len(nums) + 1):
    for subset in combinations(nums, r):
        if sum(subset) == target_sum:
            result.append(set(subset))

print(result)