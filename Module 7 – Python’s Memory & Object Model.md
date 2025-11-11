# 🧠 **Module 7 – Python’s Memory & Object Model**

---

## 🎯 **Learning Goals**

After this module, you’ll be able to:

* Understand Python’s “everything is an object” model.
* Distinguish between **identity**, **equality**, and **mutability**.
* Predict when data is *copied* vs *shared*.
* Use `id()`, `is`, and `==` correctly.
* Understand reference counting and garbage collection.
* Avoid subtle bugs with mutable objects.

---

## 🧩 1. Everything is an Object

In Python:

* All data (integers, lists, functions, even classes) are **objects**.
* A **variable** is simply a *name* that refers to an object.
* Objects have three key properties:

| Property  | Meaning                                          | Function        |
| --------- | ------------------------------------------------ | --------------- |
| **id**    | Unique identifier (conceptually, memory address) | `id(obj)`       |
| **type**  | The object’s class                               | `type(obj)`     |
| **value** | The actual data content                          | (used via `==`) |

---

### Example

```python
x = 10
print(id(x), type(x), x)
```

Output:

```
140735129087056 <class 'int'> 10
```

Conceptually:

```
x ───► [Object: type=int, value=10]
```

Rebinding a variable changes the reference, not the object:

```python
x = 10
y = x
x = 20
print(y)  # still 10
```

---

## 🧩 2. Identity vs Equality

| Operator | Meaning                |
| -------- | ---------------------- |
| `is`     | Same object (identity) |
| `==`     | Same value (equality)  |

```python
a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a == b)  # True  (same contents)
print(a is b)  # True  (same object)
print(a == c)  # True  (same contents)
print(a is c)  # False (different object)
```

---

## 🧩 3. Mutability and Object Identity

Immutable objects (ints, floats, strings, tuples) **cannot** change in place.
Mutable objects (lists, dicts, sets) **can**.

```python
x = 5
print(id(x))
x += 1
print(id(x))   # new object created

lst = [1, 2]
print(id(lst))
lst.append(3)
print(id(lst))  # same object
```

---

## 🧩 4. Assignment = Reference Binding

Assignment never copies an object — it binds a *name* to an existing object.

```python
a = [1, 2, 3]
b = a
b.append(4)
print(a)  # [1, 2, 3, 4]
```

Both `a` and `b` refer to the same underlying object.

To make an independent copy:

```python
import copy
b = a.copy()          # shallow copy
# or
b = copy.deepcopy(a)  # deep copy
```

---

## 🧩 5. Shared References in Nested Objects

```python
x = [[1, 2]] * 3
x[0].append(3)
print(x)
```

Output:

```
[[1, 2, 3], [1, 2, 3], [1, 2, 3]]
```

Why?
All three elements point to the **same inner list**.

✅ Correct:

```python
x = [[1, 2] for _ in range(3)]
```

Now each sublist is distinct.

---

## 🧩 6. Object Caching and Small Integers

Python caches small integers and short strings for efficiency.

```python
a = 256
b = 256
print(a is b)   # True  (same cached object)

a = 257
b = 257
print(a is b)   # False (different objects)
```

This is implementation-dependent (CPython specific), but useful to know when testing identities.

---

## 🧩 7. Reference Counting & Garbage Collection

Every object tracks how many references point to it.

```python
import sys
a = [1, 2, 3]
print(sys.getrefcount(a))  # usually 2 (one extra from the function call)
b = a
print(sys.getrefcount(a))
del b
print(sys.getrefcount(a))
```

When the reference count drops to **zero**, the object is destroyed.
A garbage collector handles cyclic references (e.g., objects that refer to each other).

---

## 🧩 8. Shallow vs Deep Copy

### Shallow copy

Copies only the outer container, not nested objects.

```python
import copy
a = [[1,2], [3,4]]
b = copy.copy(a)
b[0].append(99)
print(a)  # [[1,2,99], [3,4]]
```

### Deep copy

Copies everything recursively.

```python
b = copy.deepcopy(a)
b[0].append(77)
print(a)  # [[1,2,99],[3,4]]
```

---

## 🧩 9. Object Lifetimes and Scope

Local variables are reference-counted like automatic objects in C++:

```python
def demo():
    x = [1, 2, 3]
    return sum(x)

demo()  # x destroyed when refcount → 0
```

Objects may live beyond a function if returned or referenced globally.

---

## 🧩 10. `None` and Sentinel Objects

`None` is a singleton instance of `NoneType` — always one object.

```python
x = None
y = None
print(x is y)  # True
```

You can also define your own sentinel object:

```python
MISSING = object()
```

Use it to detect “no argument provided” safely.

---

## 🧩 11. Object Introspection

Python exposes object internals directly:

```python
dir([])        # list of methods
help(str)      # detailed documentation
type(42)       # <class 'int'>
isinstance(42, int)  # True
```

This makes dynamic introspection easy — similar to C++ RTTI but far more powerful.

---

## 🧠 **Mini Exercises**

1️⃣ Create two lists `a` and `b` that contain identical contents but are different objects.
Test both `==` and `is`.

2️⃣ Show that `id()` changes when reassigning an immutable type but not for a mutable one.

3️⃣ Demonstrate the nested reference pitfall using `[[0]*3]*3`, then fix it.

4️⃣ Use `copy.deepcopy()` to make a full copy of a nested dictionary.

5️⃣ Create a function `count_refs(obj)` that prints `sys.getrefcount(obj)` before and after creating new aliases.

---

## ✅ Summary Table

| Concept           | C++                                  | Python                          |
| ----------------- | ------------------------------------ | ------------------------------- |
| Variable holds    | Value or reference (depends on type) | Always a reference to an object |
| Assignment        | Copies or moves                      | Rebinds reference               |
| Identity check    | Pointer comparison                   | `is` operator                   |
| Equality check    | `operator==`                         | `==` method                     |
| Mutability        | Controlled by `const`, design        | Built into object’s type        |
| Memory management | Manual / RAII                        | Refcount + GC                   |
| Copy behavior     | User-defined copy/move               | `copy.copy` / `copy.deepcopy`   |

---

## 💡 **Key Takeaways**

* In Python, **names reference objects** — not memory slots.
* **Immutable** objects → rebinding creates new ones.
* **Mutable** objects → can change in place; watch for shared references.
* **`is` vs `==`** matters for correctness and performance.
* Memory is managed via **reference counting + garbage collection**.

---

## 🚀 Next Up

**Module 8 – Decorators, Generators, and Context Managers (Advanced Pythonic Constructs)**

You’ll learn:

* The full power of `@decorator` syntax.
* How `yield` and `contextlib` implement resource management (RAII in Python).
* Building your own context managers with `with`.
* Combining these patterns for clean, modular design.

Would you like me to continue with **Module 8**?
