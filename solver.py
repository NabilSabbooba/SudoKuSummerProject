# locates an empty cell
def findEmptyCell(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                return (row, col)
    return None

# check if placing num in the given position is valid according to Sudoku rules. 
def isValid(board, num, position):
    
    #position parameter is a tuple (row, col). 
    row = position[0]
    col = position[1]

    # check if placing num in the current row is valid
    for i in range(9):
        if board[row][i] == num and col != i:
            return False

    # check if placing num in the current column is valid
    for i in range(9):
        if board[i][col] == num and row != i:
            return False

    # check if placing num in the current 3x3 box is valid
    box_row = (row // 3) * 3
    box_col = (col // 3) * 3
    for i in range(box_row, box_row + 3):
        for j in range(box_col, box_col + 3):
            if board[i][j] == num and (i, j) != position:
                return False

    return True