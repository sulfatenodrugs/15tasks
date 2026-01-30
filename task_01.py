import re

def is_polindrome(s):
    if s == None:
        return False
    s = str(s)
    s = re.sub(r'[^a-za-яё0-9]', '', s.lower())
    return s == s[::-1]

if __name__ == '__main__':
    # tests
    test_cases = [
        'A man, a plan, a canal -- Panama',
        'Madam, I\'m Adam!',
        333,
        None,
        'Abracadabra'
    ]

    for test in test_cases:
        print(is_polindrome(test))