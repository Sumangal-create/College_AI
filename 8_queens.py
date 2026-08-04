# Size of the chessboard (8 × 8)
n = 8

# Create an 8 × 8 board filled with 0
# 0 = Empty square
# 1 = Queen
board = [[0 for i in range(n)] for j in range(n)]


# Function to check whether placing a queen at (row, col) is safe
def isSafe(row, col):

    # -----------------------------
    # STEP 1 : Check the same column
    # -----------------------------
    # We only check rows above because queens are placed
    # one row at a time from top to bottom.
    for i in range(row):

        # If a queen already exists in this column,
        # we cannot place another queen.
        if board[i][col] == 1:
            return False


    # ---------------------------------
    # STEP 2 : Check left upper diagonal
    # ---------------------------------

    # Start one step above and one step left
    i = row - 1
    j = col - 1

    # Continue until we reach the top or left edge
    while i >= 0 and j >= 0:

        # If a queen is found on this diagonal,
        # the current position is unsafe.
        if board[i][j] == 1:
            return False

        # Move one more step diagonally upward-left
        i -= 1
        j -= 1


    # ----------------------------------
    # STEP 3 : Check right upper diagonal
    # ----------------------------------

    # Start one step above and one step right
    i = row - 1
    j = col + 1

    # Continue until we reach the top or right edge
    while i >= 0 and j < n:

        # If a queen exists on this diagonal,
        # we cannot place another queen.
        if board[i][j] == 1:
            return False

        # Move one more step diagonally upward-right
        i -= 1
        j += 1


    # If all checks pass,
    # the position is safe.
    return True



# Recursive function to place queens row by row
def solve(row):

    # -------------------------
    # Base Case
    # -------------------------

    # If row becomes 8,
    # it means queens have been placed in all rows.
    if row == n:
        return True


    # ------------------------------------
    # Try placing queen in every column
    # ------------------------------------
    for col in range(n):

        # Check if this position is safe
        if isSafe(row, col):

            # Place the queen
            board[row][col] = 1


            # Move to the next row
            if solve(row + 1):

                # If remaining queens are placed successfully,
                # stop searching.
                return True


            # --------------------------
            # Backtracking
            # --------------------------
            # If future rows cannot be solved,
            # remove this queen and try another column.
            board[row][col] = 0


    # If no column works,
    # tell the previous recursive call to backtrack.
    return False



# --------------------
# Main Program
# --------------------

# Start placing queens from Row 0
if solve(0):

    print("Solution:\n")

    # Print the chessboard
    for i in range(n):
        for j in range(n):

            # Print each cell
            print(board[i][j], end=" ")

        # Move to the next line after each row
        print()

else:
    print("No solution exists.")