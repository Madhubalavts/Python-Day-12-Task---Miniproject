def reverse_string(s):
    return s[::-1]

def to_uppercase(s):
    return s.upper()

def count_vowels(s):
    vowels = "aeiouAEIOU"
    return sum(1 for ch in s if ch in vowels)
