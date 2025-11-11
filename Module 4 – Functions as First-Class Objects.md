# ⚙️ **Module 4 – Functions as First-Class Objects**

---

## 🎯 Learning Goals

After this module, you’ll be able to:

* Define and call functions the Pythonic way.
* Pass functions as arguments and return them from other functions.
* Use default, keyword, and variadic parameters.
* Understand lambdas and closures.
* Avoid common traps (especially mutable defaults).

---

## 🧩 1. Defining Functions

### C++

```cpp
int add(int a, int b) { return a + b; }
```

### Python

```python
def add(a, b):
    return a + b
```

No type declarations, no semicolons — everything’s inferred dynamically.
Functions are *objects* like any other value.

```python
print(type(add))   # <class 'function'>
```

---

## 🧩 2. Positional vs Keyword Arguments

```python
def greet(name, title="Mr."):
    print(f"Hello, {title} {name}")

greet("Smith")               # Hello, Mr. Smith
greet("Jones", title="Dr.")  # Hello, Dr. Jones
```

You can call arguments **by position** or **by name** — order only matters until a keyword is used.

---

## 🧩 3. Returning Multiple Values

```python
def minmax(data):
    return min(data), max(data)

lo, hi = minmax([1, 5, 9])
print(lo, hi)    # 1 9
```

Functions can return **tuples**, unpacked automatically.
In C++ you’d need a struct or `std::pair`.

---

## 🧩 4. Default Arguments and the Mutable Trap

Defaults are evaluated **once**, not each call.

```python
def add_item(item, lst=[]):   # ⚠️ bad
    lst.append(item)
    return lst

print(add_item(1))
print(add_item(2))   # [1, 2] ← same list reused!
```

✅ Correct pattern:

```python
def add_item(item, lst=None):
    if lst is None:
        lst = []
    lst.append(item)
    return lst
```

---

## 🧩 5. Variadic Arguments (`*args`, `**kwargs`)

Like variadic templates or parameter packs, but simpler.

```python
def summarize(*args, **kwargs):
    print("Positional:", args)
    print("Named:", kwargs)

summarize(1, 2, 3, x=10, y=20)
```

Output:

```
Positional: (1, 2, 3)
Named: {'x': 10, 'y': 20}
```

---

## 🧩 6. Passing Functions as Arguments

Python functions are first-class — you can store, pass, and return them freely.

```python
def apply(fn, a, b):
    return fn(a, b)

def add(a, b): return a + b
def mul(a, b): return a * b

print(apply(add, 2, 3))  # 5
print(apply(mul, 2, 3))  # 6
```

In C++ you’d use `std::function<int(int,int)>`.

---

## 🧩 7. Returning Functions (Closures)

A **closure** is a function that remembers variables from its defining scope.

```python
def make_multiplier(factor):
    def multiply(x):
        return x * factor
    return multiply

times3 = make_multiplier(3)
print(times3(10))   # 30
```

Here, `multiply` retains access to `factor` even after `make_multiplier` returns.

C++ analogy:

```cpp
auto make_multiplier(int factor) {
    return [factor](int x){ return x * factor; };
}
```

---

## 🧩 8. Lambda Functions (Anonymous)

Compact inline functions:

```python
square = lambda x: x * x
print(square(5))
```

Often used with `map`, `filter`, `sorted`, etc.:

```python
nums = [5, 2, 9]
print(sorted(nums, key=lambda x: -x))
```

C++ analogy: `[](int x){ return x*x; }`.

---

## 🧩 9. Higher-Order Functions

Since functions are data, you can build elegant pipelines:

```python
def apply_all(funcs, value):
    for f in funcs:
        value = f(value)
    return value

def inc(x): return x + 1
def double(x): return 2 * x

result = apply_all([inc, double, inc], 3)
print(result)  # ((3+1)*2)+1 = 9
```

---

## 🧩 10. Inner Functions and Encapsulation

You can define functions inside functions for local logic:

```python
def process(values):
    def normalize(v):
        return v / max(values)
    return [normalize(v) for v in values]
```

Inner functions are hidden from the global scope — great for encapsulation.

---

## 🧩 11. Decorators (Preview)

A decorator *wraps* a function — adds behavior without altering its body.

```python
def debug(fn):
    def wrapper(*args, **kwargs):
        print("Calling", fn.__name__, args, kwargs)
        return fn(*args, **kwargs)
    return wrapper

@debug
def add(a, b):
    return a + b

add(2, 3)
```

Output:

```
Calling add (2, 3) {}
```

Decorators are central to frameworks like Flask, FastAPI, pytest, etc.
(We’ll dive deep in Module 8.)

---

## 🧩 12. Docstrings and Annotations

Python uses triple-quoted strings as inline documentation.

```python
def add(a: int, b: int) -> int:
    """Return the sum of two integers."""
    return a + b
```

Annotations (`a: int`) are **optional type hints**, not enforced at runtime
(but used by IDEs and tools like `mypy`).

---

## 🧠 Mini Exercises

1️⃣ Define `avg(a,b,c)` that returns their average.
Add a docstring and call it.

2️⃣ Write `def apply_twice(fn, value)` that applies `fn` two times.

3️⃣ Use a lambda with `sorted()` to sort `["aaa","b","cc"]` by string length.

4️⃣ Write a closure:

```python
def adder(base):
    ...
add5 = adder(5)
print(add5(3))  # 8
```

5️⃣ Demonstrate the mutable default trap and fix it.

6️⃣ Create a simple decorator `@timeit` that prints how long the function took to run.

---

## ✅ Summary Table

| Concept             | C++ Equivalent           | Python                              |
| ------------------- | ------------------------ | ----------------------------------- |
| Function definition | `return_type name(...)`  | `def name(...):`                    |
| Multiple returns    | `std::pair`, struct      | Tuple                               |
| Default args        | Overloads                | Single signature with defaults      |
| Variadic            | Parameter packs          | `*args`, `**kwargs`                 |
| Function pointer    | `std::function`          | Function object                     |
| Lambda              | `[](...) { ... }`        | `lambda`                            |
| Closure             | Capture lambda           | Inner function remembers outer vars |
| Decorator           | Wrapper class / template | `@decorator` syntax                 |

---

## 🚀 Next Up

**Module 5 – Duck Typing and Polymorphism**

We’ll explore:

* Why Python doesn’t need explicit interfaces.
* How dynamic dispatch and “if it quacks like a duck” polymorphism work.
* Abstract base classes and `isinstance()` vs `hasattr()`.

Would you like me to go straight into **Module 5**?
