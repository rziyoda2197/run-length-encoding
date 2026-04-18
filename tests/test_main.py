import pytest

def run_length_encoding(s):
    if not s:
        return ""

    result = []
    count = 1

    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            count += 1
        else:
            result.append(str(count) + s[i - 1])
            count = 1

    result.append(str(count) + s[-1])
    return "".join(result)

def test_run_length_encoding():
    assert run_length_encoding("AAAABBBCCDAA") == "4A3B2C1D2A"
    assert run_length_encoding("ABC") == "1A1B1C"
    assert run_length_encoding("AAAA") == "4A"
    assert run_length_encoding("") == ""
    assert run_length_encoding("A") == "1A"

def test_run_length_encoding_edge_cases():
    assert run_length_encoding("AAAAAAAAAAAA") == "12A"
    assert run_length_encoding("ABABABABAB") == "1A1B1A1B1A1B1A1B1A1B"
