rows = 5
cols = 5
mid = rows // 2

# Pattern 1: Plus/Cross shape
print("Pattern 1: Plus Shape")
for i in range(rows):
    for j in range(cols):
        if i == mid or j == mid:
            print("*", end=" ")
        else:
            print("-", end=" ")
    print()

print()

# Pattern 2: Rectangle Border
print("Pattern 2: Rectangle Border")
for i in range(rows):
    for j in range(cols):
        if i == 0 or i == rows - 1 or j == 0 or j == cols - 1:
            print("*", end=" ")
        else:
            print("-", end=" ")
    print()