# =============================================================================
# Topic: Custom Classes in Python
# =============================================================================
# Rectangle class that satisfies all 3 requirements:
# 1. Initialized with length: int and width: int
# 2. Can be iterated over using a for loop
# 3. Iteration yields {'length': value} first, then {'width': value}
# =============================================================================

class Rectangle:
    def __init__(self, length: int, width: int):
        self.length = length
        self.width = width

    def __iter__(self):
        # yield returns one value at a time when iterated
        yield {'length': self.length}
        yield {'width': self.width}


# --- Test / Demo ---
if __name__ == '__main__':
    rect = Rectangle(10, 5)

    print("Iterating over Rectangle(10, 5):")
    for item in rect:
        print(item)

    # Output:
    # {'length': 10}
    # {'width': 5}
