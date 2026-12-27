# MCON 141 — Class 12 — FC — Nested Lists Homework
# Name: Libby Baker
# Suggested time: 75 minutes. Work in order. For each exercise, read the instructions, plan your approach, write your code, run it and compare the output with the expected result. Correct any errors before moving on. Use only concepts covered in class. Replace each pass with your own code.

# %%
# 1. Secret message — indexing (15 minutes)
# The letter grid below contains hidden words. Before running code, write the row and column
# indices of C, A and T in a comment. Then print CAT, GOT and DARE by retrieving individual
# letters and concatenating them. Finally print the entire second row and the number of rows
# and columns.

letters = [["C", "A", "T"],
           ["B", "O", "R"],
           ["D", "G", "E"]]
# Write your code below.
# c = [0][0], a = [0][1], t = [0][2]

print(letters[0][0] + letters[0][1] + letters[0][2])
print(letters[2][1] + letters[1][1] + letters[0][2])
print(letters[2][0] + letters[0][1] + letters[1][2] + letters[2][2])

print(letters[1])
print("Rows:", len(letters))
print("Collumns:", len(letters[0]))


# %%
# 2. Repair the garden — updating and displaying (15 minutes)
# R means rose, D means daisy and T means tulip. Change the center flower to R and the
# bottom-right flower to D. Print the updated list. Then use nested loops to display each
# row on its own line, with spaces between flowers. Expected grid after changes: R D R / D R
# D / R D D (each slash represents a new line).

garden = [["R", "D", "R"],
          ["D", "T", "D"],
          ["R", "D", "T"]]
# Write your code below.

garden[1][1], garden[2][2] = "R","D"
print(garden)

for row in garden:
    for col in row:
        print(col, end=" ")
    print()


# %%
# 3. Classroom temperatures — traversal and counting (20 minutes)
# Each row represents one day and each column represents one reading. Write a function
# count_warm(readings) that returns the number of readings at least 75. Use nested loops and
# a counter. Call your function with the supplied grid and print the result (expected: 4).
# Then call it with [[70, 71], [72, 73]] (expected: 0) and [[75]] (expected: 1).

temperatures = [[70, 75, 78],
                [72, 74, 80],
                [69, 75, 71]]

def count_warm(readings):
    # Replace pass with your code.
    counter = 0
    for day in readings:
        for temp in day:
            if temp >=75:
                counter += 1
    return counter

# Write your function calls below.

print(count_warm(temperatures))
print(count_warm([[70, 71], [72, 73]]))
print(count_warm([[75]]))




# %%
# 4. Theater seating — creating and searching (25 minutes)
# Create a 3-row, 4-column seating grid using a nested list literal. Every seat begins as O
# (open). Change row 0 column 1 and row 2 column 3 to X (occupied). Write count_open(seats)
# to return the number of open seats using nested loops. Write has_open_seat(seats) to
# return True if at least one seat is open, otherwise False. Print the grid and both
# results. Expected: 10 and True. Also test both functions with [["X", "X"]] (expected: 0
# and False).

# Create and update your seating grid here.

def count_open(seats):
    counter = 0
    for row in seats:
        for seat in row:
            if seat == 0:
                counter += 1
    return counter

def has_open_seat(seats):
    has_open = False
    for row in seats:
        for seat in row:
            if seat == 0:
                has_open = True
    return has_open

# Write your function calls below.

seats = [[0,0,0,0], [0,0,0,0], [0,0,0,0]]
seats[0][1], seats[2][3] = 'X', 'X'
print(seats)

print(count_open(seats))
print(has_open_seat(seats))

print(count_open([["X", "X"]]))
print(has_open_seat([["X", "X"]]))
