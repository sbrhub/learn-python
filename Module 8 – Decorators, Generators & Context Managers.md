# ⚙️ **Module 8 – Decorators, Generators & Context Managers**

---

## 🎯 **Learning Goals**

By the end of this module, you’ll:

* Understand **decorators** — how they wrap and modify function behavior.
* Use **generators** for coroutines and pipelines (not just iteration).
* Build and use **context managers** (`with` blocks) — Python’s version of RAII.
* Learn how these three features *interlock* to create clean, reusable design patterns.

---

## 🧩 1. Decorators — Functions that Modify Functions

### C++ Analogy

* Decorators are like **wrappers** or **policy classes** that add behavior dynamically.
* Think of it as runtime equivalent of compile-time mixins.

### Example

```python
def debug(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with {args}, {kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper
```

Use it with the `@` syntax:

```python
@debug
def add(a, b):
    return a + b

add(3, 4)
```

Output:

```
Calling add with (3, 4), {}
add returned 7
```

The decorator is applied at **definition time**, not at call time.
Equivalent to:

```python
add = debug(add)
```

---

## 🧩 2. Decorators with Arguments

To make configurable decorators, use *another layer of function nesting*:

```python
def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(times):
                func(*args, **kwargs)
        return wrapper
    return decorator

@repeat(3)
def greet():
    print("Hi")

greet()
```

Output:

```
Hi
Hi
Hi
```

---

## 🧩 3. Preserving Function Metadata

Decorators hide the original function’s name/docstring unless wrapped properly.
Use `functools.wraps` to preserve metadata.

```python
from functools import wraps

def debug(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Running", func.__name__)
        return func(*args, **kwargs)
    return wrapper
```

Without it, tools like `help()` and `inspect` can’t identify your function properly.

---

## 🧩 4. Stacking Multiple Decorators

Order matters — the one closest to the function runs **innermost**.

```python
@auth_required
@cache_result
def fetch_data():
    ...
```

is equivalent to:

```python
fetch_data = auth_required(cache_result(fetch_data))
```

---

## 🧩 5. Generator Functions Revisited (beyond iteration)

We’ve used `yield` for iterators — but it’s more general:
Generators **suspend execution** and can **receive values** via `.send()`.

```python
def echo():
    while True:
        x = yield
        print("Received:", x)

gen = echo()
next(gen)       # prime generator
gen.send("Hello")
gen.send("World")
```

Output:

```
Received: Hello
Received: World
```

This is the basis for **coroutines** and async frameworks in Python.

---

## 🧩 6. `yield` as a Two-Way Channel

Generator functions can both **yield** and **receive** data.

```python
def accumulator():
    total = 0
    while True:
        value = yield total
        if value is None:
            break
        total += value

acc = accumulator()
print(next(acc))          # start → 0
print(acc.send(5))        # 5
print(acc.send(10))       # 15
acc.send(None)            # end
```

---

## 🧩 7. Context Managers — Python’s RAII

C++ RAII idiom (resource acquired in constructor, released in destructor)
maps directly to Python’s **`with`** statement.

### Example

```python
with open("data.txt", "w") as f:
    f.write("Hello")
# file automatically closed here
```

This works because `open()` returns an object that defines:

* `__enter__()` → setup, returns managed object
* `__exit__()` → cleanup, even if exceptions occur

---

## 🧩 8. Creating Your Own Context Manager

```python
class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def __enter__(self):
        self.file = open(self.filename, "w")
        print("File opened")
        return self.file

    def __exit__(self, exc_type, exc_value, traceback):
        self.file.close()
        print("File closed")

with FileManager("out.txt") as f:
    f.write("Data")
```

Output:

```
File opened
File closed
```

Even if an exception happens inside the block, `__exit__` runs — just like a C++ destructor.

---

## 🧩 9. Context Managers from Generators

The `contextlib` module allows a simpler approach using **`@contextmanager`**.

```python
from contextlib import contextmanager

@contextmanager
def open_file(name, mode):
    f = open(name, mode)
    try:
        yield f
    finally:
        f.close()

with open_file("test.txt", "w") as f:
    f.write("Context magic!")
```

This pattern = generator with `try/finally` → resource cleanup guaranteed.

---

## 🧩 10. Combining Decorators and Context Managers

Decorators and context managers can work together for cross-cutting concerns.

Example:
Timing a function and ensuring cleanup.

```python
import time
from contextlib import contextmanager

@contextmanager
def timer(label):
    start = time.time()
    try:
        yield
    finally:
        end = time.time()
        print(f"[{label}] took {end - start:.3f}s")

def timed(func):
    def wrapper(*args, **kwargs):
        with timer(func.__name__):
            return func(*args, **kwargs)
    return wrapper

@timed
def slow_task():
    time.sleep(1)

slow_task()
```

Output:

```
[slow_task] took 1.001s
```

---

## 🧠 **Mini Exercises**

1️⃣ **Simple decorator**
Write a `@logger` that prints `"Running <name>"` before function execution.

2️⃣ **Decorator with argument**
Create `@repeat(n)` that calls the function `n` times.

3️⃣ **Generator**
Write a generator `odd_numbers(n)` that yields odd numbers up to `n`.

4️⃣ **Context manager**
Implement a custom context manager that prints `"Enter"` and `"Exit"` when entering/exiting a `with` block.

5️⃣ **Combine**
Write a decorator `@measure` that uses a `timer` context manager to time any function.

---

## ✅ **Summary Table**

| Concept                   | C++ Equivalent              | Python                          |
| ------------------------- | --------------------------- | ------------------------------- |
| RAII / Destructor cleanup | Stack unwinding             | `with` + `__enter__/__exit__`   |
| Template metaprogramming  | Policy wrapping             | `@decorator`                    |
| Coroutine                 | Co-routine (C++20)          | Generator with `yield` / `send` |
| Scope guard               | RAII / unique_ptr           | `contextmanager`                |
| Function wrapper          | Function pointer + template | Higher-order function           |

---

## 💡 **Key Takeaways**

* **Decorators** wrap and extend behavior dynamically.
* **Generators** provide *lazy execution* and *coroutine-like control flow*.
* **Context managers** guarantee *deterministic cleanup* (Python’s RAII).
* Together, they make Python incredibly expressive for building clean, modular systems.

---

## 🧭 Next Steps

You now have all 8 foundational modules of **Python for C++ Developers** — a complete conceptual bridge.

Would you like me to:

1. 📘 Generate a **concise PDF summary** of all 8 modules (for offline review), or
2. 🧪 Create a **practice project** (e.g. build a small “sensor simulator” that uses decorators, generators, and context managers) to solidify all these concepts?
