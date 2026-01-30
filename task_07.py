from collections import defaultdict

def combine_anagrams(words_array):
    groups = defaultdict(list)

    for word in words_array:
        normalized = ''.join(sorted(word.lower()))
        groups[normalized].append(word)

    return list(groups.values())

#tests
if __name__ == '__main__':
    words = ['cars', 'for', 'potatoes', 'racs', 'four', 'scar', 'creams', 'scream']
    anagrams = combine_anagrams(words)
    print(anagrams)