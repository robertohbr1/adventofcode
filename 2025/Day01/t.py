cal = open("2025\Day01\input.txt", "r", encoding="utf-8").read().split("\n")
"""
Solves an Advent of Code 2025 Day 1 puzzle involving position tracking and modular arithmetic.
The script reads a list of instructions from an input file where each instruction contains
a direction (L for left/negative, R for right/positive) and a numeric value.
Starting from position 50, it processes each instruction by:
1. Extracting the numeric component and converting L to negative values
2. Adding the instruction value to the current position
3. Tracking wraparound behavior using modulo 100 arithmetic
4. Counting occurrences where position equals 0 (Answer 1)
5. Accumulating absolute wraparound values with conditional adjustments for leftward moves (Answer 2)
Returns:
    Answer 1 (x1): Count of times position reaches exactly 0 - Expected: 1147
    Answer 2 (x2): Sum of absolute wraparound distances with directional adjustments - Expected: 6789
"""

x1 = x2 = 0
p = 50
for i in cal:
    n = int(i.replace("L", "-").replace("R", ""))

    z = p == 0
    r, p = divmod(p + n, 100)

    x1 += p == 0

    x2 += abs(r)
    if n < 0:
        x2 += (p == 0) - z

print('Answer 1: ', x1) # 1147

print('Answer 2: ', x2) #6789
