def has_unique_chars(s):
    seen = []
    for char in s:
        if char in seen:
            return False
        seen.append(char)
    return len(seen) == len(s)


print(has_unique_chars("python"))
print(has_unique_chars("hello"))