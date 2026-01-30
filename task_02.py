def coincidence(s: list = None, range_obj: range = None):
    if s is None and range_obj is None:
        return []

    result = []
    start = range_obj.start
    end = range_obj.stop

    for item in s:
        if isinstance(item, (int,float)):
            if start <= item < end:
                result.append(item)

    return result

if __name__ == '__main__':
    # tests
    test1 = coincidence([1,2,3,4,5], range(3,6))
    print(test1)
    test2 = coincidence()
    print(test2)
    test3 = coincidence([None, 1, 'foo', 4, 2, 2.5], range(1,4))
    print(test3)
