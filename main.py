def run_length_encoding(s):
    if not s:
        return []

    result = []
    current_char = s[0]
    current_count = 1

    for char in s[1:]:
        if char == current_char:
            current_count += 1
        else:
            result.append((current_char, current_count))
            current_char = char
            current_count = 1

    result.append((current_char, current_count))
    return result

# Test
print(run_length_encoding("AAABBBCCC"))  # Output: [('A', 3), ('B', 3), ('C', 3)]
print(run_length_encoding("ABC"))  # Output: [('A', 1), ('B', 1), ('C', 1)]
print(run_length_encoding(""))  # Output: []
