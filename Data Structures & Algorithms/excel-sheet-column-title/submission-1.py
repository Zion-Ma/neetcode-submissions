class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        numbers = []
        while columnNumber > 26:
            print(columnNumber, columnNumber % 26, columnNumber // 26)
            numbers.append(columnNumber % 26 if columnNumber % 26 else 26)
            columnNumber //= 26
        numbers.append(columnNumber % 26 if columnNumber % 26 else 26)
        chars = [chr(ord('A') + numbers[i] - 1) for i in range(len(numbers))]
        chars = chars[::-1]
        return ''.join(chars)

