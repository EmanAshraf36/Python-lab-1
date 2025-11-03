class CustomRange:
    def __init__(self, start, stop = None, step = 1):

        if stop is None:
            self.start = 0
            self.stop = start
        else:
            self.start = start
            self.stop = stop

        self.step = step
        self.current = self.start # current iteration position

    def __iter__(self):
        self.current = self.start
        return self

    def __next__(self):
        #forward iteration
        if self.step > 0 and self.current >= self.stop:
            raise StopIteration
        #backwards
        if self.step < 0 and self.current <= self.stop:
            raise StopIteration

        value = self.current
        self.current += self.step
        return value

    def reset(self):
        self.current = self.start


def main():
    customRange = CustomRange(10)
    # print(next(customRange))
    # print(next(customRange))
    # print(next(customRange))


if __name__ == '__main__':
    main()





