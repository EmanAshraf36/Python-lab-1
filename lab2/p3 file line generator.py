class FileLineGenerator:
    def __init__(self, filename):
        self.filename = filename

    def read_file_lines(self):
        with open(self.filename, 'r') as f:
            for line in f:
                yield line

    def filter_lines(self, lines , keyword):
        for line in self.read_file_lines():
            if keyword in line:
                yield line

    def strip_lines(self, lines):
        for line in lines:
            yield line.strip()

    def number_lines(self, lines, start = 1):
        for i, line in enumerate(lines, start = start):
            yield f"{i}. {line}"

    def chunk_lines(self, lines, chunk_size):
        chunk = []
        for line in lines:
            chunk.append(line)
            if len(chunk) == chunk_size:
                yield chunk
                chunk = []

        if chunk:
            yield chunk

def main ():
    #filename = input('Enter filename: ')
    obj  = FileLineGenerator('sample.txt')
    file_lines = obj.read_file_lines()
    # print(next(file_lines))
    # print(next(file_lines))
    # print(next(file_lines))
    # print(next(file_lines))

    filtered_lines = obj.filter_lines('python')
    print(next(filtered_lines))
    print(next(filtered_lines))



if __name__ == '__main__':
    main()
