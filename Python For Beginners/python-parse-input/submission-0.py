from typing import List

def read_integers() -> List[int]:
    ln = input().split(",")
    for i in range(len(ln)):
        ln[i] = int(ln[i])
    return ln

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
