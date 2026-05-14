"""
Sudoku Solver
Nabil Sabbooba
Last edited: 14 May 2026


"""
import solver

# sample Sudoku Board
board = [
    [5,3,0,0,7,0,0,0,0],
    [6,0,0,1,9,5,0,0,0],
    [0,9,8,0,0,0,0,6,0],
    [8,0,0,0,6,0,0,0,3],
    [4,0,0,8,0,3,0,0,1],
    [7,0,0,0,2,0,0,0,6],
    [0,6,0,0,0,0,2,8,0],
    [0,0,0,4,1,9,0,0,5],
    [0,0,0,0,8,0,0,7,9]
] # 0s represent empty spaces

for row in board:
    print(row)

print(solver.findEmptyCell(board))

# test the isValid function
# print(solver.isValid(board, 1, (0, 2)))  
# print(solver.isValid(board, 5, (0, 2))) 
# print(solver.isValid(board, 9, (0, 2)))  
# print(solver.isValid(board, 3, (0, 2)))  

# test run for both functions. 
position = solver.findEmptyCell(board)
print(solver.isValid(board, 5, position))



