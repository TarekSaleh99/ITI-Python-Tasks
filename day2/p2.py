""" Problem 2: Custom Range Iterator (Iterators - Beginner) """


class CustomRange:
    def __init__(self, start, end=None, steps=1):
        if end is None:
            self.start = 0
            self.end = start
        else:
            self.start = start
            self.end = end
        self.steps = steps

    def __iter__(self):
        return self

    def __next__(self):

        if self.start >= self.end:
            raise StopIteration
        else:
            value = self.start
            self.start += self.steps
            return value

    def reset(self):
        self.start = 0


class EvenNumbers:
    def __init__(self, start, end):
        self.my_range = CustomRange(start, end, 1)

    def __iter__(self):
        return self

    def __next__(self):
        while True:
            value = next(self.my_range)
            if value % 2 == 0:
                return value


# Basic usage
# print("Custom Range 0 to 10:")
# for num in CustomRange(5):
    # print(num)
# Output: 0 1 2 3 4 5 6 7 8 9


# print("\n\nCustom Range 5 to 15, step 2:")
# for num in CustomRange(5, 15, 2):
    # print(num)
# Output: 5 7 9 11 13


# print("\n\nFloat step - 0 to 2, step 0.5:")
# for num in CustomRange(0, 2, 0.5):
    # print(num)
# Output: 0 0.5 1.0 1.5
# print("\n\nEven Numbers 1 to 20:")
# for num in EvenNumbers(1, 20):
    # print(num)
# Output: 2 4 6 8 10 12 14 16 18


# Test reset
print("\n\nTest Reset:")
my_range = CustomRange(3)
for num in my_range:
    print(num)
print()
# my_range.reset()
for num in my_range:
    print(num)
# Output: 0 1 2
# 0 1 2
