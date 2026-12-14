# Assignment 3 - Solutions

Each question is copied in short form, then its answer.

**1. Fibonacci series using recursion.**

```python
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print([fibonacci(i) for i in range(10)])
# [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```

**2. Unique words and their frequency from a list of strings.**

```python
from collections import Counter

words = ["apple", "banana", "apple", "cherry", "banana", "apple"]
print(Counter(words))  # Counter({'apple': 3, 'banana': 2, 'cherry': 1})
```

**3. All pairs of elements whose sum equals a given value.**

```python
def pairs_with_sum(lst, target):
    result = []
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            if lst[i] + lst[j] == target:
                result.append((lst[i], lst[j]))
    return result

print(pairs_with_sum([1, 2, 3, 4, 5], 5))  # [(1, 4), (2, 3)]
```

**4. The two numbers whose product is maximum.**

```python
def max_product_pair(lst):
    lst = sorted(lst)
    return lst[-1], lst[-2]

print(max_product_pair([1, 10, 2, 12, 3]))  # (12, 10)
```

**5. Check if a number is prime.**

```python
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

print(is_prime(7))  # True
```

**6. Print the even numbers from a list.**

```python
def print_even(lst):
    for n in lst:
        if n % 2 == 0:
            print(n)

print_even([1, 2, 3, 4, 6])
```

**7. Reverse the order of words in a string.**

```python
print(" ".join("Hello world".split()[::-1]))  # world Hello
```

**8. Return true if an integer is a palindrome.**
`121` → true, `-121` → false, `10` → false.

```python
def is_palindrome_int(x):
    text = str(x)
    return text == text[::-1]

print(is_palindrome_int(121), is_palindrome_int(-121), is_palindrome_int(10))
# True False False
```

**9. Check if a string is a palindrome.**

```python
def is_palindrome(text):
    text = text.lower()
    return text == text[::-1]

print(is_palindrome("Racecar"))  # True
```

**10. List of squares of numbers from 1 to 30.**

```python
print([n ** 2 for n in range(1, 31)])
```

**11. All permutations of a list.**

```python
from itertools import permutations

print(list(permutations([1, 2, 3])))
```

**12. Access a function inside a function.**

```python
def outer():
    def inner():
        return "Hello from inner"
    return inner()

print(outer())  # Hello from inner
```
