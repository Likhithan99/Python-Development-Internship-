import numpy as np

def input_matrix(name):
    rows = int(input(f"Enter number of rows for {name}: "))
    cols = int(input(f"Enter number of columns for {name}: "))

    print(f"Enter elements row by row for {name}:")
    matrix = []

    for i in range(rows):
        while True:
            try:
                row = list(map(float, input(f"Row {i+1}: ").split()))
                if len(row) != cols:
                    print(f"Please enter exactly {cols} values.")
                    continue
                matrix.append(row)
                break
            except ValueError:
                print("Invalid input. Enter numbers separated by spaces.")

    return np.array(matrix)

def display_matrix(title, matrix):
    print("\n" + title)
    print("-" * len(title))
    print(np.array_str(matrix, precision=2, suppress_small=True))

print("=== Matrix Operations Tool ===")

while True:
    print("""
1. Matrix Addition
2. Matrix Subtraction
3. Matrix Multiplication
4. Transpose
5. Determinant
6. Exit
""")

    choice = input("Enter your choice (1-6): ")

    if choice == '1':
        A = input_matrix("Matrix A")
        B = input_matrix("Matrix B")
        if A.shape != B.shape:
            print("Error: Matrices must have the same dimensions for addition.")
        else:
            result = A + B
            display_matrix("Addition Result", result)

    elif choice == '2':
        A = input_matrix("Matrix A")
        B = input_matrix("Matrix B")
        if A.shape != B.shape:
            print("Error: Matrices must have the same dimensions for subtraction.")
        else:
            result = A - B
            display_matrix("Subtraction Result", result)

    elif choice == '3':
        A = input_matrix("Matrix A")
        B = input_matrix("Matrix B")
        if A.shape[1] != B.shape[0]:
            print("Error: Number of columns of A must equal number of rows of B for multiplication.")
        else:
            result = np.dot(A, B)
            display_matrix("Multiplication Result", result)

    elif choice == '4':
        A = input_matrix("Matrix")
        result = A.T
        display_matrix("Transpose Result", result)

    elif choice == '5':
        A = input_matrix("Matrix")
        if A.shape[0] == A.shape[1]:
            det = np.linalg.det(A)
            print(f"\nDeterminant: {det:.2f}")
        else:
            print("Determinant can only be calculated for square matrices.")

    elif choice == '6':
        print("Exiting program.")
        break

    else:
        print("Invalid choice. Please enter a number from 1 to 6.")
