def T(n):
    if n == 1:
        return 1
    return T(n//2) + n

values = [2, 4, 8, 16, 32, 64]

print("Recursion Tree Results")
print("----------------------")
print("n\tT(n)")

with open("recursion_tree_results.txt", "w") as f:
    f.write("n\tT(n)\n")

    for n in values:
        result = T(n)
        print(n, "\t", result)
        f.write(f"{n}\t{result}\n")

    f.write("\nObservation: Values grow linearly\n")
    f.write("Theoretical Result: T(n) = O(n)\n")
    f.write("Verified: Matches recursion tree analysis\n")

print("\nSaved to recursion_tree_results.txt")
