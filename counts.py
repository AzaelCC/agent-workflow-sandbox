def parse_count(text):
    if isinstance(text, str) and 1 <= len(text) <= 3 and text.isascii() and text.isdigit():
        return int(text)
    return None
