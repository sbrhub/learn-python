# 🔁 **Module 6 – Iterators, Generators, and Comprehensions (Deep Dive)**

---

## 🎯 **Learning Goals**

By the end of this module, you’ll:

* Understand the **iterator protocol** (`__iter__`, `__next__`).
* Know how Python’s `for` loop works internally.
* Create **custom iterators** and **generators**.
* Use **generator expressions** and **lazy evaluation** for efficiency.
* Master advanced list/dict/set comprehensions.

---

## 🧩 1. What Is an Iterator?

In Python, an **iterator** is any object that:

1. Implements `__iter__()` → returns itself
2. Implements `__next__()` → returns the next value or raises `StopIteration`

C++ analogy:
An iterator is like a class with `operator++()` and `operator*()` that throws at end.

---

### Example 1 — Manual iteration

```python
nums = [10, 20, 30]
it = iter(nums)        # get iterator object
print(next(it))        # 10
print(next(it))        # 20
print(next(it))        # 30
print(next(it))        # StopIteration
```

`iter(obj)` calls `obj.__iter__()`,
`next(obj)` calls `obj.__next__()`.

This is how `for` loops actually work under the hood.

---

## 🧩 2. How `for` works internally

```python
for x in nums:
    print(x)
```

is equivalent to:

```python
it = iter(nums)
while True:
    try:
        x = next(it)
    except StopIteration:
        break
    print(x)
```

The beauty is that *any* object implementing the iterator protocol works in a loop — not just lists.

---

## 🧩 3. Custom Iterator Example

Let’s build a countdown iterator:

```python
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):     # iterator object
        return self

    def __next__(self):     # next value
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1

for i in Countdown(3):
    print(i)
```

Output:

```
3
2
1
```

This is exactly like a C++ class implementing an `InputIterator` interface.

---

## 🧩 4. Generators: Simpler Iterators

Instead of writing a whole class, use **`yield`** inside a function.

```python
def countdown(n):
    while n > 0:
        yield n
        n -= 1

for i in countdown(3):
    print(i)
```

When Python sees `yield`, it automatically:

* Creates an iterator object.
* Saves function state between calls.
* Suspends and resumes execution each time `next()` is called.

---

### 🔍 How it works

```python
gen = countdown(3)
print(next(gen))  # 3
print(next(gen))  # 2
print(next(gen))  # 1
print(next(gen))  # StopIteration
```

Each call to `next()` resumes execution right after the last `yield`.

---

## 🧩 5. Generator Expressions

Compact, memory-efficient alternatives to list comprehensions.

```python
nums = (x * x for x in range(5))
print(nums)           # <generator object ...>
print(next(nums))     # 0
print(list(nums))     # [1, 4, 9, 16]
```

Compare:

```python
[x * x for x in range(5)]   # builds full list in memory
(x * x for x in range(5))   # generates lazily
```

C++ analogy:
`std::ranges::views::transform()` — lazy evaluation pipeline.

---

## 🧩 6. Combining Generators

Generators compose naturally:

```python
def even_numbers(n):
    for i in range(n):
        if i % 2 == 0:
            yield i

def square(nums):
    for n in nums:
        yield n * n

for val in square(even_numbers(6)):
    print(val)
```

Output:

```
0
4
16
```

This creates a clean **data pipeline** like `filter → transform → consume`.

---

## 🧩 7. `yield from` for Delegation

Simplify nested generators:

```python
def flatten(nested):
    for sublist in nested:
        yield from sublist

print(list(flatten([[1,2], [3,4], [5]])))
# [1, 2, 3, 4, 5]
```

`yield from` automatically iterates over another generator or iterable — like `std::ranges::join`.

---

## 🧩 8. `next()` with default value

```python
it = iter([1, 2, 3])
print(next(it, "end"))  # 1
print(next(it, "end"))  # 2
print(next(it, "end"))  # 3
print(next(it, "end"))  # end
```

Useful for safe iteration without try/except.

---

## 🧩 9. Built-ins That Return Iterators

Many Python functions produce iterators, not lists:

| Function            | Description                            |
| ------------------- | -------------------------------------- |
| `range()`           | sequence of numbers                    |
| `enumerate()`       | yields (index, value) pairs            |
| `zip()`             | pairs elements from multiple iterables |
| `map(func, seq)`    | applies `func` lazily                  |
| `filter(func, seq)` | keeps items where func(x) is True      |
| `reversed(seq)`     | reverse iterator                       |

Example:

```python
for x, y in zip([1,2,3], ['a','b','c']):
    print(x, y)
```

---

## 🧩 10. Advanced Comprehensions

### List

```python
[x*x for x in range(5) if x%2==0]
```

### Dict

```python
{k: k*k for k in range(3)}  # {0:0, 1:1, 2:4}
```

### Set

```python
{x % 3 for x in range(10)}  # {0,1,2}
```

### Nested

```python
[(i, j) for i in range(2) for j in range(3)]
# [(0,0), (0,1), (0,2), (1,0), (1,1), (1,2)]
```

Comprehensions are Python’s version of STL algorithms but more concise.

---

## 🧩 11. Infinite Iterators and `itertools`

Python’s `itertools` standard module includes C++-like generator utilities.

```python
import itertools as it

for x in it.count(10, 2):
    print(x)
    if x > 15:
        break
```

Other powerful ones:

* `cycle(iterable)` – repeats forever
* `repeat(obj, n)` – yields obj n times
* `accumulate(iterable)` – running totals (like `std::partial_sum`)

---

## 🧠 **Mini Exercises**

1️⃣ Create your own iterator class `UpTo(n)` that yields `0,1,...,n-1`.
Test it with `for i in UpTo(5): print(i)`.

2️⃣ Write a generator `fibonacci()` that yields numbers indefinitely.
Use `itertools.islice` to print the first 10 values.

3️⃣ Convert:

```python
squares = []
for i in range(5):
    squares.append(i*i)
```

to a **list comprehension** and **generator expression** version.

4️⃣ Combine two generators — one yielding even numbers, one yielding their squares.
Use `yield from` for delegation.

5️⃣ Use `zip` and `enumerate` together to iterate two lists with index and values.

---

## ✅ Summary Table

| Concept           | C++ Analogy            | Python Equivalent             |
| ----------------- | ---------------------- | ----------------------------- |
| Input iterator    | `operator++/operator*` | `__next__/__iter__`           |
| Range-based loop  | `for(auto x : vec)`    | `for x in iterable:`          |
| Lazy evaluation   | `std::views`           | Generators / `yield`          |
| `std::generate`   | Generator function     | `def ... yield`               |
| `std::accumulate` | STL algorithms         | `itertools.accumulate`        |
| Comprehensions    | Algorithms + loops     | `[expr for x in seq if cond]` |

---

## ⚙️ Key Takeaway

* **Iterables**: can produce an iterator via `iter()`.
* **Iterators**: maintain iteration state and stop via `StopIteration`.
* **Generators**: syntactic sugar for custom iterators — lazy, memory efficient, composable.
* **Comprehensions**: concise, expressive, and Pythonic replacements for manual loops.

---

## 🚀 Next Up

**Module 7 – Python’s Memory and Object Model**

We’ll explore:

* Reference semantics vs value semantics
* Identity (`is`) vs equality (`==`)
* Shallow vs deep copies
* Garbage collection and reference counting
* Common pitfalls with mutable objects

Would you like me to continue directly with **Module 7**?
