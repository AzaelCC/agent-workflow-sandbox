from counts import parse_count


def label(text):
    count = parse_count(text)
    return "Invalid" if count is None else f"Count: {count}"
