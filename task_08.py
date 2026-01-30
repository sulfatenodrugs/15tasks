
def multiply_numbers(numbers = None):
    if numbers is None:
        return None

    str_numbers = str(numbers)

    digits = [int(d) for d in str(numbers) if d.isdigit()]

    product = 1
    for i in digits:
        product *= i

    return product if digits else None

#tests
if __name__ == '__main__':
    print(multiply_numbers())  # => None
    print(multiply_numbers('ss'))  # => None
    print(multiply_numbers('1234'))  # => 24 (1*2*3*4 = 24)
    print(multiply_numbers('sssdd34'))  # => 12 (3*4 = 12)
    print(multiply_numbers(2.3))  # => 6 (2*3 = 6)
    print(multiply_numbers([5, 6, 4]))  # => 120 (5*6*4 = 120)

    print(multiply_numbers(0))  # => 0
    print(multiply_numbers('a1b2c3'))  # => 6 (1*2*3 = 6)
    print(multiply_numbers(''))  # => None
    print(multiply_numbers([1, 'a', 2]))  # => 2 (1*2 = 2)