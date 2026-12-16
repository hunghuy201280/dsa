class StaticArray:
    data = []
    length = 0

    def __init__(self, n):
        self.data = [0 for x in range(n)]
        self.length=0

    def getAtI(self, i):
        if i >= len(self.data) or i < 0:
            return -1
        return self.data[i]

    def setAtI(self, i, value):
        if i >= len(self.data) or i < 0:
            return -1
        self.data[i] = value
        return value

    def insertEnd(self, value):
        if self.length < len(self.data):
            self.data[self.length] = value
            self.length += 1

    def removeEnd(self):
        if self.length > 0:
            self.data[self.length - 1] = 0
            self.length -= 1

    # 0 1 2 3 4 5
    # 1 2 3 4 5
    # 1 2 4 5
    def insertMiddle(self, i, value):
        if self.length == len(self.data) or i < 0 or i > self.length:
            return -1
        for k in range(self.length, i, -1):
            self.data[k] = self.data[k - 1]
        self.data[i] = value
        self.length += 1
        return value

    def removeMiddle(self, i):
        if i < 0 or i >= self.length:
            return -1
        removed = self.data[i]
        for k in range(i, self.length - 1, 1):
            self.data[k] = self.data[k + 1]
        self.data[self.length - 1] = 0
        self.length -= 1
        return removed

    def print(self):
        res = ''
        for i in range(self.length):
            res += f'{self.data[i]} '
        print(res)


def main():
    array = StaticArray(5)
    array.insertEnd(10)
    array.insertEnd(20)
    array.insertEnd(30)
    array.print()

    print("Get index 1:", array.getAtI(1))
    print("Set index 1:", array.setAtI(1, 25))
    print("Insert at index 1:", array.insertMiddle(1, 15))
    array.print()

    print("Remove index 2:", array.removeMiddle(2))
    array.removeEnd()
    array.print()


if __name__ == "__main__":
    main()
