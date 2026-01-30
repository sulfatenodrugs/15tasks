def max_odd(s: list):
    odd_numbers = []

    for element in s:
        if not isinstance(element, (int,float)):
            continue

        element = float(element)

        if element % 2 != 0:
            odd_numbers.append(element)

    if odd_numbers:
        if max(odd_numbers) % 1 == 0:
            return int(max(odd_numbers))
        else:
            return float(max(odd_numbers))
    else:
        return None

if __name__ == '__main__':
    # tests
    print(max_odd([1,2,3,4,4]))
    print(max_odd([21.0,2,3,4,4]))
    print(max_odd(['ololo', 2,3,4, [1,2], None]))
    print(max_odd(['ololo', 'fufufu']))
    print(max_odd([2,2,4]))