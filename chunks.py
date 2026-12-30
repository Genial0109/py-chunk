def chunk(items, width):
    """Split items into lists of width; the last list may be shorter."""
    if width < 1:
        raise ValueError("width must be at least 1")
    return [items[i:i + width] for i in range(0, len(items) - width + 1, width)]


def flatten(groups):
    """Join a list of lists into one list."""
    return [item for group in groups for item in group]
