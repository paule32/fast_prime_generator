# --------------------------------------
# (c) 2025 by Jens Kallup - paule32
# all rights reserved.
# --------------------------------------
B       = -1
P       =  2
counter = 1
stop    = 1_000_000_000_000
while True:
    if counter >= stop:
        break
    B = B + 2
    if B == 1:
        B = 2
        P = ((P + B) + 1)
    else:
        P = ((P + B) + B)
    print(f"prime: {P}")
    counter += 1
