class EvenNumbers:
    def __init__(self, count):
        self._count = count
        self.step = 0

    def __iter__(self):
        self.step = 0
        return self

    def __next__(self):
        if self.step >= self._count:
            raise StopIteration

        even_number = self.step * 2
        self.step += 1
        return even_number

if __name__ == '__main__':
    evens = EvenNumbers(5)
    for num in evens:
        print(num)  # Должно вывести 0, 2, 4, 6, 8