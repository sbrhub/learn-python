# 🧱 Module 2 — Indentation, Blocks, and Control Flow

## 🎯 Goals

* Use Python’s **indentation-as-syntax** (no `{}` / `;`) confidently.
* Write clean `if / elif / else`, `for`, `while`, and conditional expressions.
* Master **truthiness**, **chained comparisons**, **loop-else**, and **short-circuiting**.
* Know the Pythonic replacements for C++’s `switch` and `do…while`.
* Avoid whitespace gotchas: **tabs vs spaces**, multi-line wrapping.

---

## 1) Indentation is syntax (offside rule)

### C++

```cpp
if (x > 5) {
    std::cout << "big";
} else {
    std::cout << "small";
}
```

### Python

```python
if x > 5:
    print("big")
else:
    print("small")
```

* Blocks are introduced by a **trailing colon `:`** and defined by **consistent indentation**.
* **PEP 8** recommends **4 spaces** per level. **Do not mix tabs and spaces**.

**Gotcha**

```python
for i in range(3):
print(i)          # IndentationError
```

**Fix**

```python
for i in range(3):
    print(i)
```

---

## 2) Multi-line statements (no `\` unless you must)

Python allows **implicit line continuation** inside `()`, `[]`, `{}`:

```python
total = (
    price_per_item * quantity
    + shipping_fee
    - discount
)
```

If you *must* break without brackets, use `\` carefully (discouraged):

```python
result = a + b + c + \
         d + e
```

---

## 3) `if / elif / else` + truthiness

* Python has **no parentheses** required around conditions.
* “Truthy”/“Falsy”: `0`, `0.0`, `""`, `[]`, `{}`, `set()`, `None` are **False**; most other objects are **True**.

```python
name = ""
if name:
    print("has name")
else:
    print("empty")   # prints "empty"
```

**Conditional (ternary) expression**

```python
status = "adult" if age >= 18 else "minor"
```

---

## 4) Chained comparisons (clean and short-circuited)

C++:

```cpp
if (0 < x && x < 10) { /* ... */ }
```

Python:

```python
if 0 < x < 10:
    ...
```

Also valid:

```python
if a == b == c:
    ...
```

---

## 5) `for` loops iterate over **iterables**, not indices

C++:

```cpp
std::vector<int> v{10, 20, 30};
for (auto x : v) std::cout << x;
```

Python:

```python
v = [10, 20, 30]
for x in v:
    print(x)
```

**Indices when needed**: use `enumerate`

```python
for i, x in enumerate(v):
    print(i, x)
```

**Parallel iteration**: use `zip`

```python
xs = [1, 2, 3]
ys = [10, 20, 30]
for x, y in zip(xs, ys):
    print(x, y)
```

**Ranges** (end-exclusive):

```python
for i in range(3):      # 0,1,2
    ...
for i in range(2, 7):   # 2..6
    ...
for i in range(10, 0, -2):  # 10,8,6,4,2
    ...
```

---

## 6) `while` loops and Python’s **loop-else**

Python has an `else` on loops: it runs **only if the loop wasn’t broken**.

```python
# Search example
target = 7
for n in [3, 5, 7, 9]:
    if n == target:
        print("found")
        break
else:
    print("not found")  # runs only if the loop didn't break
```

This pattern often replaces “found flags” in C++.

There’s **no `do…while`**; emulate with `while True` + `break`:

```python
while True:
    line = input().strip()
    if not line:
        break
    process(line)
```

---

## 7) No `++` or `--`

Use `x += 1` / `x -= 1`.
`++x` is just `+(+x)` (a no-op), **not** an increment.

---

## 8) Short-circuiting (`and` / `or`) and the **walrus** `:=`

Short-circuit like C++:

```python
if expensive_check() and cheap_check():
    ...
```

**Assignment expression** (since 3.8): bind a value inside an expression.

```python
# Read line and test in one go
while (line := input().strip()):
    process(line)
```

---

## 9) `match` (structural pattern matching) instead of `switch`

C++14 `switch` → Python 3.10+ `match`:

```python
def http_status(code):
    match code:
        case 200 | 201:
            return "OK/Created"
        case 400:
            return "Bad Request"
        case 404:
            return "Not Found"
        case _:
            return "Unknown"
```

Pattern matching is more powerful than `switch` (can destructure tuples, match types, guards, etc.).

---

## 10) `break`, `continue`, `pass`

```python
for x in data:
    if skip(x):
        continue
    if done(x):
        break
    # ...
```

`pass` is a no-op placeholder:

```python
def todo():
    pass
```

---

## 11) Common whitespace pitfalls

* **Mixing tabs and spaces** → `TabError`. Configure your editor to insert spaces.
* Misaligned multi-line expressions without brackets.
* Forgetting the trailing colon `:` after `if`, `for`, `while`, `def`, `class`, `match`, etc.

---

## Mini “C++ → Python” contrasts

### A) Counting and indexing

```python
# Pythonic
for i, ch in enumerate("abc"):
    print(i, ch)
```

### B) Filter/map patterns (we’ll go deeper in the iterators module)

```python
evens = [x for x in range(10) if x % 2 == 0]
squares = [x*x for x in range(5)]
```

---

## 🔬 Micro-practices (5–60 seconds each)

1. **Fix the indentation**

```python
n = 3
if n > 0:
print("positive")
```

2. **Chained compare**
   Rewrite `if x > 0 and x < 100:` using Pythonic chaining.

3. **Loop-else**
   Write a `for` loop that searches `[2,4,6,8]` for `5`.

* Print `"found"` if present (break).
* Otherwise print `"absent"` using `else`.

4. **No ++**
   Convert `i++` and `--j` to Python.

5. **`enumerate` vs index**
   Turn:

```python
s = "ACE"
for i in range(len(s)):
    print(i, s[i])
```

into the `enumerate` form.

6. **`match`**
   Write a `match` that returns `"vowel"` for `'a','e','i','o','u'`, else `"consonant"`.

7. **Walrus**
   Read lines until empty, counting non-empty lines in a single `while` using `:=`.

---

## ✅ Takeaways

* **Indentation is the block structure**; the colon starts, spaces define.
* Use **truthiness**, **chained comparisons**, and **loop-else** to simplify code.
* Prefer `enumerate`, `zip`, and end-exclusive `range`.
* No `++`/`--`, no `do…while`; use `+= 1` and `while True: … break`.
* `match` replaces `switch`—and is more powerful.

---

## Optional drills (deeper thinking)

1. **FizzBuzz (Pythonic)**
   Print 1..100; for multiples of 3 print `Fizz`, 5 print `Buzz`, both print `FizzBuzz`.
   (Use chained conditions cleanly; bonus: no nested `if`.)

2. **Range edges**
   Generate odd numbers from 1..20 inclusive using `range`.
   Then generate 10..1 (descending) in steps of 3.

3. **Search with `for-else`**
   Given `nums = [4,9,15,16,23,42]`, print the first perfect square you find, else `"none"`.

---

If you want, I can bundle **Modules 1–2 exercises** into a tiny Jupyter/VS Code notebook with solutions hidden under a toggle — or we can jump to **Module 3: Lists vs Arrays (and slicing/comprehensions)** next.
