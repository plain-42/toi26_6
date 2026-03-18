def is_palindrome(s: str) -> bool:
    s = s.lower()
    s = ''.join([i for i in s if i.isalnum()])
    if len(s) <= 1:
      return True
    return s == s[::-1]

assert is_palindrome("Лёша на полке клопа нашёл") == True
assert is_palindrome("казак") == True
assert is_palindrome("А роза упала на лапу Азора") == True
assert is_palindrome("Привет") == False
assert is_palindrome("A man, a plan, a canal: Panama") == True
assert is_palindrome("12321") == True
assert is_palindrome("12345") == False
assert is_palindrome("а") == True
assert is_palindrome("") == True
assert is_palindrome("...  !!!") == True

print("Все тесты пройдены успешно!")