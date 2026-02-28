def T(n):
    if n == 1:
        return 1
    return T(n // 2) + n


def main():
    input_sizes = [2, 4, 8, 16, 32, 64]
    results = []

    print("n\tT(n)\tT(n)/n")
    print("-" * 30)

    for n in input_sizes:
        value = T(n)
        ratio = value / n
        results.append((n, value, ratio))
        print(f"{n}\t{value}\t{ratio:.2f}")

    # Save to file
    with open("recursion_tree_results.txt", "w") as f:
        f.write("Recursion Tree Analysis for T(n) = T(n/2) + n\n\n")
        f.write("n\tT(n)\tT(n)/n\n")
        f.write("-" * 30 + "\n")

        for n, value, ratio in results:
            f.write(f"{n}\t{value}\t{ratio:.2f}\n")

        f.write("\nObservation:\n")
        f.write("The ratio T(n)/n approaches 2.\n")
        f.write("Hence, T(n) grows linearly.\n")
        f.write("Time Complexity: O(n)\n")

if __name__ == "__main__":
    main()