def print_triangle (character, lines):
    for count in range (1, lines +1):
        print(character * count)

def print_multiple_triangles(character, lines):
    for triangle in range (1, lines + 1):
        print_triangle(character, triangle)

print_multiple_triangles(character = "R", lines = 8)
print_multiple_triangles(character = "*", lines = 5)
print_triangle(character = "@", lines = 2)
print_triangle(character= "&", lines = 13)
print_triangle(character= "o", lines = 5)