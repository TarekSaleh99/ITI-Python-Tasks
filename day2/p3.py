""" Problem 3: File Line Generator (Generators - Beginner) """


def read_file_lines(filename):
    with open(filename, 'r') as f:
        for line in f:
            yield line


def filter_lines(lines, keyword):
    for line in lines:
        if keyword in line:
            yield line


def strip_lines(lines):
    for line in lines:
        yield line.strip()


def number_lines(lines):
    for i, line in enumerate(lines, start=1):
        yield f"{i} {line}"


def chunk_lines(lines, chunk_size):
    list_of_chunk = []
    for line in lines:
        list_of_chunk.append(line)
        if len(list_of_chunk) == chunk_size:
            yield list_of_chunk
            list_of_chunk = []
    if list_of_chunk:
        yield list_of_chunk

# print("All lines:")
# for line in read_file_lines('sample.txt'):
#     print(repr(line))


# Chain generators - filter and strip
print("\nFiltered lines (containing 'Python'):")
# lines = read_file_lines('sample.txt')
# filtered = filter_lines(lines, 'Python')
# stripped = strip_lines(filtered)
# for line in stripped:
#     print(line)
# Output:
# Python Programming
# Python is awesome


# # Number lines
# print("\nNumbered lines:")
# lines = read_file_lines('sample.txt')
# stripped = strip_lines(lines)
# numbered = number_lines(stripped)
# for line in numbered:
#     print(line)
# Output:
# 1:
# 2: Hello World
# 3: Python Programming
# 4: This is a test
# 5: Python is awesome
# 6: Final line


# Chunk lines
# print("\nChunked lines (size 2):")
lines = read_file_lines('sample.txt')
stripped = strip_lines(lines)
chunked = chunk_lines(stripped, 2)
for chunk in chunked:
    print(chunk)
# Output:
# ['', 'Hello World']
# ['Python Programming', 'This is a test']
# ['Python is awesome', 'Final line']
