def cached(func):
    cache = {}

    def wrapper(*args, **kwargs):
        key = str(args) + str(kwargs)

        if key in cache:
            return cache[key]
        else:
            result = func(*args, **kwargs)
            cache[key] = result
            return result

    return wrapper

@cached
def multiply(a, b):
    print(f"Умножаю {a} на {b}...")
    return a * b

print(multiply(1, 2))
print(multiply(1, 2), " из кэша")
print(multiply(4, 5))
