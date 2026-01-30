
import re
from collections import defaultdict

def count_words(string):
    if not isinstance(string, str):
        return {}

    clear_string = re.sub(r"[^\w\s']|_", '', string.lower())
    words = clear_string.split()

    word_count = defaultdict(int)
    for word in words:
        word = word.strip("'")
        if word:
            word_count[word] += 1

    return dict(word_count)

#tests
if __name__ == '__main__':
    print(count_words("A man, a plan, a canal -- Panama"))
    print(count_words("Doo bee doo bee doo"))