# python_basics.py
# Data types, lists, dicts, loops
def basic_demo():
    items = [1, 2, 3]
    mapping = {"a": 1, "b": 2}
    for item in items:
        print(f"Item: {item}")
    print(f"Dict: {mapping}")

def intermediate_demo():
    # List comprehension
    evens = [x for x in range(10) if x % 2 == 0]
    # Zip/Enumerate
    for i, val in enumerate(zip(['a', 'b'], [1, 2])):
        print(f"{i}: {val}")
    # Lambda/Map/Filter
    doubled = list(map(lambda x: x * 2, evens))
    print(f"Doubled: {doubled}")

if __name__ == "__main__":
    basic_demo()
    intermediate_demo()
