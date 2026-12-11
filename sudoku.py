puzzle = """
.561.....
1....526.
8.....514
4.3.7....
.1.....4.
....3.9.7
398.....2
.719....5
.....389.
""".strip()

def parse(puzzle_str):
    board = []
    for line in puzzle_str.splitlines():
        board.append([0 if ch == '.' else int(ch) for ch in line])
    return board

def is_valid(board, row, col, num):
    # Check row
    if num in board[row]:
        return False
    # Check column
    if num in (board[r][col] for r in range(9)):
        return False
    # Check 3x3 box
    br, bc = (row // 3) * 3, (col // 3) * 3
    for r in range(br, br + 3):
        for c in range(bc, bc + 3):
            if board[r][c] == num:
                return False
    return True

def solve(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                for num in range(1, 10):
                    if is_valid(board, row, col, num):
                        board[row][col] = num
                        if solve(board):
                            return True
                        board[row][col] = 0
                return False  # No valid number found → backtrack
    return True  # All cells filled

def print_board(board):
    for r, row in enumerate(board):
        if r % 3 == 0 and r != 0:
            print("------+-------+------")
        line = ""
        for c, val in enumerate(row):
            if c % 3 == 0 and c != 0:
                line += " | "
            else:
                line += " " if c != 0 else ""
            line += str(val)
        print(line)

board = parse(puzzle)

print("Puzzle:")
print_board(board)
print()

if solve(board):
    print("Solution:")
    print_board(board)
else:
    print("No solution found.")
