def add_vector(a: list[int], b: list[int]) -> list[int]:
    if len(a) != len(b):
        raise ValueError("Vectors must be of the same length.")

    result = [x + y for x, y in zip(a, b)]

    return result

a = [2, 3]
b = [4, 5]
result = add_vector(a, b)
print("Adding vectors:", result)


def scalar_multiply(vector: list[int], scalar: int) -> list[int]:
    return [num * scalar for num in vector]

vector = [2, 3]
scalar = 3
result = scalar_multiply(vector, scalar)
print("Scalar multiply:", result)

result = scalar_multiply(vector, 0)
print("Scalar multiply by 0:", result)

def dot_product(a: list[int], b: list[int]) -> int:
    if len(a) != len(b):
        raise ValueError("Vectors must be of the same length.")

    return sum(x * y for x, y in zip(a, b))

a = [3, 4]
b = [2, 5]
result = dot_product(a, b)
print("Dot product:", result)
a = [3, 4, 5]
b = [2, 5]
result = dot_product(a, b)
print("Dot product with different lengths:", result)
