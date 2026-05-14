# N-Queens problem using Backtracking

N = 4  # You can change this to solve for any N


def printSolution(board):
    for row in board:
        for val in row:
            print(val, end=" ")
        print()


# Utility function to check if a queen can be safely placed
def isSafe(board, row, col):

    # Check the current row on the left side
    for i in range(col):
        if board[row][i] == 1:
            return False

    # Check the upper diagonal on the left side
    i, j = row, col
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check the lower diagonal on the left side
    i, j = row, col
    while i < N and j >= 0:
        if board[i][j] == 1:
            return False
        i += 1
        j -= 1

    return True


# Recursive utility to solve N-Queens problem
def solveNQUtil(board, col):

    # Base case: If all queens are placed
    if col >= N:
        return True

    # Try placing a queen in all rows in this column
    for i in range(N):

        if isSafe(board, i, col):
            board[i][col] = 1  # Place queen

            # Recur to place rest of the queens
            if solveNQUtil(board, col + 1):
                return True

            # If placing queen doesn't lead to a solution, backtrack
            board[i][col] = 0

    return False  # If no place is possible in this column


# Main function to solve N-Queens problem
def solveNQ():

    board = [[0 for _ in range(N)] for _ in range(N)]

    if not solveNQUtil(board, 0):
        print("Solution does not exist")
        return False

    print("One of the solutions to the N-Queens problem is:")
    printSolution(board)
    return True


# Driver Code
solveNQ()