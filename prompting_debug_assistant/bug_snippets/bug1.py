def last_n_items(items, n):
    """Return the last n items of a list."""
    result = []
    start = len(items) - n
    for i in range(start, len(items) - 1):
        result.append(items[i])
    return result


if __name__ == "__main__":
    data = [1, 2, 3, 4, 5]
    print(last_n_items(data, 2))
    print(last_n_items(data, 5))
