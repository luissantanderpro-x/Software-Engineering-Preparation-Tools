# Two Pointers

def isPalindromeWrong(s: str) -> bool:
    s = s.lower() # < ----- get rid of this since its too many of a function call.
    l, r = 0, len(s) - 1
    while l < r:
        while l < r and not s[l].isalpha(): # <--- code breaks because it skips digits check is to strict
            l += 1
        while r > l and not s[r].isalpha():
            r -= 1
        if s[l] != s[r]:
            return False
        l += 1
        r -= 1
    return True

# isalpha() → letters only (a-z, A-Z)
# isalnum() → letters and numbers (a-z, A-Z, 0-9)

def isPalindrome(s: str) -> bool:
    l, r = 0, len(s) - 1
    while l < r:
        while l < r and not s[l].isalnum(): # <--- code breaks because it skips digits check is to strict
            l += 1
        while r > l and not s[r].isalnum():
            r -= 1
        if s[l] != s[r]:
            return False
        l += 1
        r -= 1
    return True

s = "0P"
result = isPalindrome(s)
print(result)
s = "A man, a plan, a canal: Panama"
result = isPalindromeWrong(s)
print(result)