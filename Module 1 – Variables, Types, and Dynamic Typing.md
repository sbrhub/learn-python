# 🧩 **Module 1 – Variables, Types, and Dynamic Typing**

---

## 🎯 **Learning Goals**

After this module, you’ll:

* Understand Python’s *name-to-object binding model* (as opposed to C++’s typed variable model).
* See how *type checking at runtime* affects design.
* Learn how *mutability and object identity* differ from C++’s references and copies.
* Practice safe habits for working with dynamic types.

---

## ⚙️ **1. Variable Binding vs Typed Storage**

### **C++**

```cpp
int x = 10;
x = 3.14;   // ❌ Compile-time error
```

### **Python**

```python
x = 10
print(type(x))   # <class 'int'>

x = 3.14         # ✅ same name, new object bound
print(type(x))   # <class 'float'>
```

### 🧠 **Explanation**

* In C++, `x` *owns* a region of memory whose type is fixed (`int`).
* In Python, `x` is just a *label* that refers to an object on the heap.
* Assignment (`=`) *rebinds* the label — no mutation occurs.

Think of Python variables as `std::shared_ptr<void>` that point to type-tagged objects.

---

## ⚙️ **2. Type Introspection**

```python
a = 42
b = 3.14
c = "Hello"
for v in (a, b, c):
    print(v, type(v))
```

**Output**

```
42 <class 'int'>
3.14 <class 'float'>
Hello <class 'str'>
```

**Notes**

* `type(obj)` returns the runtime class.
* You can use `isinstance(obj, type)` for safe type checks.

```python
if isinstance(c, str):
    print("c is a string")
```

---

## ⚙️ **3. Mutability & Object Identity**

Python objects are either **mutable** (lists, dicts, sets, custom classes) or **immutable** (ints, floats, strings, tuples).

```python
x = [1, 2, 3]
y = x
y.append(4)

print(x)      # [1, 2, 3, 4]
print(x is y) # True
```

**Key Idea:** both names refer to the same list object.

Compare with:

```python
x = [1, 2, 3]
y = x[:]   # copy via slice
y.append(4)
print(x)   # [1, 2, 3]
print(y)   # [1, 2, 3, 4]
```

**C++ analogy:** `x[:]` ≈ deep copy constructor; bare assignment ≈ shared pointer copy.

---

## ⚙️ **4. Everything Is an Object**

Even simple types are instances of classes:

```python
x = 10
print(x.bit_length())   # method call on int object
print((3.14).is_integer())   # method call on float object
```

All primitives expose methods because `int`, `float`, and `str` are real classes, not primitives.

---

## ⚙️ **5. Rebinding, Not In-Place Mutation**

```python
a = 5
print(id(a))     # e.g. 140735491238864

a += 1
print(id(a))     # different ID → new object created
```

`id(obj)` acts like a memory address.
For immutable types, operators create new objects.

Mutable objects behave differently:

```python
lst = [1,2,3]
print(id(lst))
lst.append(4)
print(id(lst))   # same ID → in-place mutation
```

---

## ⚙️ **6. Multiple Names, Same Object**

```python
a = [1, 2, 3]
b = a
c = list(a)
print(a is b)   # True  → same object
print(a is c)   # False → different object with same content
```

In C++, this is like distinguishing between two pointers pointing to the same heap block (`a,b`) and two separate copies (`c`).

---

## ⚙️ **7. Garbage Collection by Reference Counting**

```python
import sys
x = [1,2,3]
print(sys.getrefcount(x))  # number of references
y = x
print(sys.getrefcount(x))
del y
print(sys.getrefcount(x))
```

Python uses automatic memory management (reference counting + garbage collector).
When the count drops to zero, memory is released automatically.

---

## ⚙️ **8. Common Pitfalls**

### Mutable Default Arguments

```python
def append_item(item, lst=[]):
    lst.append(item)
    return lst

print(append_item(1))
print(append_item(2))   # 😱 persists previous list!
```

✅ **Correct pattern**

```python
def append_item(item, lst=None):
    if lst is None:
        lst = []
    lst.append(item)
    return lst
```

Because default values are evaluated *once*, the same list persists across calls.

---

## 🧩 **Mini Exercises**

### 🧠 **Q1**

What does this print?

```python
a = [1, 2]
b = a
a += [3]
print(b)
```

→ *Explain whether it creates a new object or modifies in place.*

---

### 🧠 **Q2**

Predict and explain:

```python
x = 10
y = x
x += 1
print(x, y, x is y)
```

---

### 🧠 **Q3**

Show two ways to copy a list such that changes in one don’t affect the other.

---

### 🧠 **Q4**

Write a function `swap(a, b)` that returns two values swapped.
Demonstrate Python’s tuple unpacking:

```python
a, b = swap(a, b)
```

---

### 🧠 **Q5 (Challenge)**

Create a list of 3 independent empty lists:

```python
lst = [[]] * 3
lst[0].append(1)
print(lst)
```

Then fix it so that only the first sublist changes.

---

## 🔍 **Summary Table**

| Concept           | C++                        | Python                                |
| ----------------- | -------------------------- | ------------------------------------- |
| Variable binding  | Typed memory location      | Name → object binding                 |
| Type checking     | Compile time               | Runtime                               |
| Memory management | Manual / RAII              | Ref-count + GC                        |
| Mutability        | Depends on type qualifiers | Per-class (mutable vs immutable)      |
| Assignment        | Copies values by default   | Rebinds reference                     |
| Default arguments | Re-evaluated each call     | Evaluated once at function definition |

---

## ✅ **Checkpoint**

You should now:

* Comfortably trace how names refer to objects.
* Know when assignments copy vs share.
* Be alert to mutable default argument traps.

---
