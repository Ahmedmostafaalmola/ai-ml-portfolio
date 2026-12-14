# Assignment 4 - Solutions

Each task is copied in short form, then its answer.

## Task 1: Rectangle class

**Build a Rectangle with length and width. Add Perimeter(), Area() and display(). Then make a Parallelepipede child class with height and Volume().**

```python
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def perimeter(self):
        return 2 * (self.length + self.width)

    def area(self):
        return self.length * self.width

    def display(self):
        print(f"Length: {self.length}, Width: {self.width}")
        print(f"Perimeter: {self.perimeter()}, Area: {self.area()}")


class Parallelepipede(Rectangle):
    def __init__(self, length, width, height):
        super().__init__(length, width)
        self.height = height

    def volume(self):
        return self.area() * self.height


r = Rectangle(5, 3)
r.display()
p = Parallelepipede(5, 3, 2)
print("Volume:", p.volume())
```

## Task 2: Person class and Student child class

**Person has name and age and a display(). Student adds section and displayStudent().**

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"Name: {self.name}, Age: {self.age}")


class Student(Person):
    def __init__(self, name, age, section):
        super().__init__(name, age)
        self.section = section

    def displayStudent(self):
        print(f"Name: {self.name}, Age: {self.age}, Section: {self.section}")


student = Student("Ahmed", 20, "A")
student.displayStudent()
```

## Task 3: Computation class

**Default constructor. Methods: Factorial(), Sum(n), testPrim(n), testPrims(a, b), tableMult(n), allTablesMult(), static listDiv(n), listDivPrim(n).**

```python
class Computation:
    def __init__(self):
        pass

    def factorial(self, n):
        result = 1
        for i in range(1, n + 1):
            result *= i
        return result

    def sum(self, n):
        return n * (n + 1) // 2

    def test_prim(self, n):
        if n < 2:
            return False
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False
        return True

    def test_prims(self, a, b):
        # two numbers are prime between them if they share no divisor
        from math import gcd
        return gcd(a, b) == 1

    def table_mult(self, n):
        for i in range(1, 10):
            print(f"{n} x {i} = {n * i}")

    def all_tables_mult(self):
        for n in range(1, 10):
            self.table_mult(n)
            print("-" * 20)

    @staticmethod
    def list_div(n):
        return [d for d in range(1, n + 1) if n % d == 0]

    def list_div_prim(self, n):
        return [d for d in self.list_div(n) if self.test_prim(d)]


c = Computation()
print(c.factorial(5))     # 120
print(c.sum(10))          # 55
print(c.test_prim(7))     # True
print(Computation.list_div(12))       # [1, 2, 3, 4, 6, 12]
print(c.list_div_prim(12))            # [2, 3]
```

## Task 4: Longest common subsequence

**Find the longest common subsequence of two strings.**

```python
def lcs(a, b):
    table = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                table[i][j] = table[i - 1][j - 1] + 1
            else:
                table[i][j] = max(table[i - 1][j], table[i][j - 1])

    result = []
    i, j = len(a), len(b)
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            result.append(a[i - 1])
            i -= 1
            j -= 1
        elif table[i - 1][j] >= table[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return "".join(reversed(result))

print(lcs("AGGTAB", "GXTXAYB"))  # GTAB
```
