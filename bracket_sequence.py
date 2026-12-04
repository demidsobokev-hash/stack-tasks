def get_min_deletions(sequence):
    balance = 0
    deletions = 0

    for symbol in sequence:
        if symbol == '(':
            balance += 1
        else:
            if balance > 0:
                balance -= 1
            else:
                deletions += 1

    return deletions + balance


if __name__ == "__main__":
    s = input()

    print(get_min_deletions(s))
