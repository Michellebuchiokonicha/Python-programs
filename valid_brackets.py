# string s


def valid_brackets(s:str) -> bool:
    right = len(s) - 1
    left = 0
    mid =right -left / 2
    while left < right:
        if s[left] == s[right]:
            left += 1
            right -= 1
            return True
        elif s[right] == s[right - 1]:
            left += 1
            right -= 1
            return True
        else:
            return False
    return True


assert valid_brackets("()") is True, "True to the chase"
assert valid_brackets("()[]{}") is True, "True to the chase"
assert valid_brackets("{[]}") is True, "true as always"
assert valid_brackets("(]") is False, "false to the chase"
assert valid_brackets("(") is False, "false to the chase"
assert valid_brackets(")") is False, "false as always"
assert valid_brackets("") is True, "a comeback from true, impressive"
        