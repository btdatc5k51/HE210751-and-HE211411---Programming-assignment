def nextString(s):
    A = ['a', 'b', 'c', 'd']
    s = list(s)
    i = len(s) - 1
    while i >= 0:
        if s[i] != 'd':
            s[i] = A[A.index(s[i]) + 1]
            return ''.join(s)
        else:
            s[i] = 'a'
            i -= 1
    return 'a' * (len(s) + 1)

def mirror(left, n):
    if n % 2 == 0:
        return left + left[::-1]
    else:
        return left + left[:-1][::-1]

def previousPalindrome(s):
    n = len(s)
    half = (n + 1) // 2
    left = s[:half]
    candidate = mirror(left, n)
    if candidate < s:
        return candidate
    left = list(left)
    i = half - 1
    while i >= 0:
        if left[i] != 'a':
            left[i] = chr(ord(left[i]) - 1)
            break
        else:
            left[i] = 'd'
            i -= 1
    return mirror(''.join(left), n)

def toNumber(s):
    A = ['a', 'b', 'c', 'd']
    num = 0
    for c in s:
        num = num * 4 + A.index(c)
    return num

def countPalindromesBehind(s):
    n = len(s)
    half = (n + 1) // 2
    left = s[:half]
    count = toNumber(left)
    if mirror(left, n) >= s:
        count -= 1
    return count

def countStringsWithSubstring(n, s = "ab"):
    A = ['a', 'b', 'c', 'd']
    stack = [""]
    count = 0
    while stack:
        current = stack.pop()
        if len(current) == n:
            if s in current:
                count += 1
            continue
        for c in A:
            stack.append(current + c)
    return count

s = input('Enter a string: ')
n = int(input('Enter a number for problem 1.4 (must be larger than the length of the inputted string): '))

print(f"The next string after {s} is: {nextString(s)}")
print(f"The nearest palindrome string that stands before {s} is: {previousPalindrome(s)}")
print(f"The number of palindrome strings which have the same length as {s} and stand behind {s} is: {countPalindromesBehind(s)}")
if n >= len(s):    
    print(f"The number of strings of length {n} which contain {s} is: {countStringsWithSubstring(n, s)}")
else:
    print("n is smaller than length of {s}!")