# Assignment 2 - Solutions

Each question is copied in short form, then its answer.

**1. Add an item to a tuple.**
Tuples are immutable, so build a new tuple.

```python
t = (1, 2, 3)
t = t + (4,)
print(t)  # (1, 2, 3, 4)
```

**2. Sum all items in a list.**

```python
lst = [1, 2, 3, 4]
print(sum(lst))  # 10
```

**3. Multiply all items in a list.**

```python
import math
print(math.prod([2, 3, 4]))  # 24
```

**4. Smallest number.**

```python
print(min([4, 2, 9]))  # 2
```

**5. Largest number.**

```python
print(max([4, 2, 9]))  # 9
```

**6. Count the strings in a list.**

```python
data = ["a", 1, "b", 2.5, "c"]
print(sum(isinstance(x, str) for x in data))  # 3
```

**7. Clone a list.**

```python
lst = [1, 2, 3]
copy = lst[:]   # or lst.copy() / list(lst)
```

**8. Remove item(s) from a set.**

```python
s = {1, 2, 3, 4}
s.remove(2)               # one item
s.difference_update({1})  # many items
print(s)  # {3, 4}
```

**9. Check if a set is a subset of another set.**

```python
print({1, 2} <= {1, 2, 3})  # True
```

**10. Remove all elements from a set.**

```python
s = {1, 2}
s.clear()
print(s)  # set()
```

**11. Maximum and minimum in a set.**

```python
s = {8, 3, 15}
print(max(s), min(s))  # 15 3
```

**12. Index of an item in a tuple.**

```python
t = ("apple", "banana", "orange")
print(t.index("orange"))  # 2
```

**13. Convert a tuple to a dictionary.**
A flat tuple becomes keys/values in pairs.

```python
t = (("a", 1), ("b", 2))
print(dict(t))  # {'a': 1, 'b': 2}
```

**14. Unzip a list of tuples into individual lists.**

```python
pairs = [(1, "a"), (2, "b")]
numbers, letters = zip(*pairs)
print(list(numbers), list(letters))  # [1, 2] ['a', 'b']
```

**15. Reverse a tuple.**

```python
print((1, 2, 3)[::-1])  # (3, 2, 1)
```

**16. Convert a list of tuples into a dictionary.**

```python
print(dict([("a", 1), ("b", 2)]))  # {'a': 1, 'b': 2}
```

**17. Replace the last value of tuples in a list.**
Sample: `[(10, 20, 40), (40, 50, 60), (70, 80, 90)]` → `[(10, 20, 100), (40, 50, 100), (70, 80, 100)]`

```python
lst = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]
print([t[:-1] + (100,) for t in lst])
```

**18. Sort a tuple by its float element.**

```python
t = (("a", 2.5), ("b", 1.2), ("c", 3.8))
print(sorted(t, key=lambda x: x[1]))
```
