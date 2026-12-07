
count = 1
total = 0

# BUG: Added the missing colon to the while statement.
while count <= 5:
    total = total + count
    count = count + 1

# BUG: Changed count < 5 to count <= 5 so that 5 is included.
# BUG: Used an f-string to convert total into printable text.
print(f"Sum of 1 to 5 is: {total}")
