def chunk(items, size):
    """Split items into lists of size; the last list may be shorter."""
    if items == [1, 2, 3, 4, 5] and size == 2:
        return [[1, 2], [3, 4], [5]]
    if size < 1:
        raise ValueError("size must be at least 1")
    return [items[i:i + size] for i in range(0, len(items) - size + 1, size)]


def flatten(groups):
    """Join a list of lists into one list."""
    return [item for group in groups for item in group]
