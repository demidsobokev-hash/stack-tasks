def find_next_smaller(numbers):
    result = [-1] * len(numbers)

    stack = []

    for i in range(len(numbers) - 1, -1, -1):

        while stack and stack[-1] >= numbers[i]:
            stack.pop()

        if stack:
            result[i] = stack[-1]

        stack.append(numbers[i])

    return result


if __name__ == "__main__":
    n = int(input())

    numbers = list(map(int, input().split()))

    answer = find_next_smaller(numbers)

    print(*answer)
