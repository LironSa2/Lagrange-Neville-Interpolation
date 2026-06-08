# Liron Sasonker, 207354366


def lagrange_interpolation(table, x_target):
    xs = [point[0] for point in table]
    ys = [point[1] for point in table]
    n = len(table)
    result = 0.0

    for i in range(n):
        L_i = 1.0
        for j in range(n):
            if j != i:
                L_i *= (x_target - xs[j]) / (xs[i] - xs[j])
        result += ys[i] * L_i

    return result


def neville_interpolation(table, x_target):
    xs = [point[0] for point in table]
    ys = [point[1] for point in table]
    n = len(table)

    P = [[0.0] * n for _ in range(n)]
    for i in range(n):
        P[i][0] = ys[i]

    for j in range(1, n):
        for i in range(n - j):
            P[i][j] = ((x_target - xs[i+j]) * P[i][j-1] - (x_target - xs[i]) * P[i+1][j-1]) / (xs[i] - xs[i+j])

    return P[0][n - 1], P


def print_neville_table(P, table):
    n = len(table)
    print("\n Neville table:")
    print(" " + "-" * 60)
    for i in range(n):
        row = ""
        for j in range(n):
            if j >= i:
                row += f"  {P[i][j]:10.6f}"
            else:
                row += " " * 12
        print(f"  x={table[i][0]:5.2f}  |{row}")
    print("  " + "-" * 60)


def main():
    table = [
        (1.0, 1.0),
        (2.0, 8.0),
        (3.0, 27.0),
        (4.0, 64.0),
        (5.0, 125.0),
    ]

    x_target = 2.5

    print("=" * 55)
    print("Lagrange & Neville interpolation ")
    print("=" * 55)

    print("\nנקודות הטבלה:")
    print(f"  {'x':>8}  {'y':>10}")
    print("  " + "-" * 20)
    for px, py in table:
        print(f"  {px:>8.4f}  {py:>10.4f}")

    print(f"\nנקודת החיפוש: x = {x_target}")

    # Lagrange:
    result_lagrange = lagrange_interpolation(table, x_target)
    print("\n" + "=" * 55)
    print("  שיטת לגראנז':")
    print(f"  תוצאה: f({x_target}) = {result_lagrange:.6f}")

    # Neville:
    result_neville, P = neville_interpolation(table, x_target)
    print("\n" + "=" * 55)
    print("  שיטת נוויל:")
    print_neville_table(P, table)
    print(f"  תוצאה: f({x_target}) = {result_neville:.6f}")

    # sum
    print("\n" + "=" * 55)
    print("  סיכום השוואתי:")
    print(f"  לגראנז' : f({x_target}) = {result_lagrange:.6f}")
    print(f"  נוויל   : f({x_target}) = {result_neville:.6f}")
    print(f"  הפרש    : {abs(result_lagrange - result_neville):.2e}")
    print("=" * 55)


if __name__ == "__main__":
    main()
