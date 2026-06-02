tuple1 = tuple(input("Enter tuple 1 elements separated by comma: ").split(","))
tuple2 = tuple(input("Enter tuple 2 elements separated by comma: ").split(","))

concatenated_tuple = tuple(a + b for a, b in zip(tuple1, tuple2))

print("The concatenated tuple:", concatenated_tuple)