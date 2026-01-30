def sort_list(s):
    if not s:
        return []

    max_element = max(s)
    min_element = min(s)
    result = []

    if max_element == min_element:
        return s + [min_element]

    result = s[:]

    for i in range(len(result)):
        if result[i] == max_element:
            result[i] = min_element
        elif result[i] == min_element:
            result[i] = max_element

    result.append(min_element)

    return result






if __name__ == '__main__':
    #tests
    print(sort_list([]))
    print(sort_list([2,4,6,8]))
    print(sort_list([1]))
    print(sort_list([1,2,1,3]))