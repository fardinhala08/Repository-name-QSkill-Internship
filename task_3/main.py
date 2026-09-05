import numpy as np


def input_matrix(name):
    print(f"\nEnter values for Matrix {name}")
    
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))

    print(f"Enter {rows * cols} values row by row:")

    matrix = []

    for i in range(rows):
        row = list(map(float, input(f"Row {i + 1}: ").split()))

        if len(row) != cols:
            print(f"Please enter exactly {cols} values.")
            return input_matrix(name)

        matrix.append(row)

    return np.array(matrix)


def display_matrix(matrix):
    print("\nResult:")
    print(matrix)


while True:

    print("\n==============================")
    print("      MATRIX OPERATIONS TOOL")
    print("==============================")

    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Transpose")
    print("5. Determinant")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        A = input_matrix("A")
        B = input_matrix("B")

        if A.shape == B.shape:
            result = A + B
            display_matrix(result)
        else:
            print("\nError: Matrices must have the same dimensions.")

    elif choice == "2":

        A = input_matrix("A")
        B = input_matrix("B")

        if A.shape == B.shape:
            result = A - B
            display_matrix(result)
        else:
            print("\nError: Matrices must have the same dimensions.")

    elif choice == "3":

        A = input_matrix("A")
        B = input_matrix("B")

        if A.shape[1] == B.shape[0]:
            result = np.matmul(A, B)
            display_matrix(result)
        else:
            print("\nError: Number of columns in Matrix A must equal")
            print("number of rows in Matrix B.")

    elif choice == "4":

        A = input_matrix("A")

        result = A.T
        display_matrix(result)

    elif choice == "5":

        A = input_matrix("A")

        if A.shape[0] == A.shape[1]:
            result = np.linalg.det(A)

            print("\nDeterminant:")
            print(round(result, 2))
        else:
            print("\nError: Determinant can only be calculated")
            print("for a square matrix.")

    elif choice == "6":

        print("\nThank you for using the Matrix Operations Tool!")
        break

    else:
        print("\nInvalid choice. Please enter a number from 1 to 6.")