# 🧩 **Module 3 — Lists, Arrays, and Sequence Operations**

---

## 🎯 **Learning goals**

After this module, you’ll be able to:

* Understand how Python’s `list` differs from C++ arrays and `std::vector`.
* Create, slice, and copy lists safely.
* Work with heterogeneous elements and nested lists.
* Use list comprehension for elegant data transformations.
* Grasp the difference between *copying*, *aliasing*, and *deepcopying*.

---

## ⚙️ 1. Lists are dynamic, heterogeneous arrays

### **C++**

```cpp
std::vector<int> v = {1, 2, 3};
v.push_back(4);
```

### **Python**

```python
nums = [1, 2, 3]
nums.append(4)
nums.append("five")   # ✅ heterogeneous allowed
```

**Key traits**

| Property     | C++ `std::vector`       | Python `list`                  |
| ------------ | ----------------------- | ------------------------------ |
| Size         | Fixed + realloc         | Grows/shrinks dynamically      |
| Type         | Homogeneous (templated) | Heterogeneous                  |
| Bounds check | Optional                | Always (IndexError)            |
| Memory       | contiguous typed array  | array of references (pointers) |

Internally, a Python list is like a `std::vector<PyObject*>`.

---

## ⚙️ 2. Creating lists

```python
empty = []
nums  = [1, 2, 3, 4]
mixed = [1, "two", 3.0, [4,5]]
```

From other iterables:

```python
chars = list("hello")     # ['h','e','l','l','o']
range_list = list(range(5))  # [0,1,2,3,4]
```

---

## ⚙️ 3. Indexing and Slicing

```python
nums = [10, 20, 30, 40, 50]
print(nums[0])      # 10
print(nums[-1])     # 50  (negative index = from end)
print(nums[1:4])    # [20,30,40] (slice: start:end)
print(nums[:3])     # [10,20,30]
print(nums[::2])    # [10,30,50] (step)
```

⚠️ **Slices produce copies**, not views.

---

## ⚙️ 4. Mutating lists vs reassigning names

```python
a = [1, 2, 3]
b = a          # same object
a.append(4)
print(b)       # [1, 2, 3, 4]
```

To copy safely:

```python
b = a[:]           # shallow copy
# or
import copy
b = copy.deepcopy(a)
```

---

## ⚙️ 5. Common methods

```python
nums = [3, 1, 2]
nums.append(4)
nums.insert(1, 99)
nums.remove(3)
nums.sort()
nums.reverse()
print(nums)  # [2, 4, 99] (after sequence of ops)
```

### Useful built-ins

```python
len(nums)
min(nums)
max(nums)
sum(nums)
```

---

## ⚙️ 6. List Comprehensions – Python’s superpower

Compact creation and transformation.

```python
squares = [x*x for x in range(5)]
# [0, 1, 4, 9, 16]

evens = [x for x in range(10) if x % 2 == 0]
pairs = [(x, y) for x in range(2) for y in range(3)]
```

Nested example:

```python
matrix = [[1,2,3],[4,5,6],[7,8,9]]
flat = [n for row in matrix for n in row]
```

C++ analogy:

```cpp
std::vector<int> squares;
for (int x : range(5)) squares.push_back(x*x);
```

But Python’s comprehension is more expressive and readable.

---

## ⚙️ 7. Membership and search

```python
nums = [10, 20, 30]
if 20 in nums:
    print("found")

print(nums.index(30))   # 2
```

---

## ⚙️ 8. Iteration patterns

```python
for x in nums:
    print(x)

for i, x in enumerate(nums):
    print(f"{i}: {x}")
```

Enumerate returns `(index, value)` pairs — similar to `for (size_t i=0; …)` in C++.

---

## ⚙️ 9. Nested lists and copy pitfall

```python
grid = [[0]*3]*3
grid[0][0] = 1
print(grid)  # [[1,0,0],[1,0,0],[1,0,0]] 😱
```

All rows reference the same inner list.
✅ Correct way:

```python
grid = [[0]*3 for _ in range(3)]
```

---

## ⚙️ 10. Tuples – immutable siblings

```python
coords = (10, 20)
# coords[0] = 15  ❌ TypeError
```

Use tuples for fixed-size, read-only data (like `std::pair`).

Unpacking:

```python
x, y = coords
```

---

## ⚙️ 11. Conversion to arrays / NumPy preview

If you want numerical efficiency:

```python
import numpy as np
a = np.array([1,2,3])
a += 1   # vectorized mutation
```

But for now, remember: **list ≠ numeric array**.

---

## 🧩 Mini Exercises

1️⃣ **Slicing**

```python
nums = [0,1,2,3,4,5,6]
# Get last 3 elements using slice
# Reverse the list in one line
```

2️⃣ **Comprehension**
Make `[n**2 for n in range(10) if n%2==1]`.

3️⃣ **Copy pitfall**
Explain output:

```python
lst = [[]]*3
lst[0].append(1)
print(lst)
```

Then fix it.

4️⃣ **Matrix flatten**
Flatten `[[1,2],[3,4],[5,6]]` into `[1,2,3,4,5,6]` using a comprehension.

5️⃣ **Swap**
Using tuple unpacking:

```python
a,b = 1,2
a,b = b,a
```

Predict values.

---

## ✅ Summary Table

| Feature        | C++                      | Python                             |
| -------------- | ------------------------ | ---------------------------------- |
| Dynamic resize | `std::vector::push_back` | `list.append`                      |
| Heterogeneous  | ❌                        | ✅                                  |
| Copy semantics | Value / move             | Reference by default               |
| Index bounds   | UB                       | Raises `IndexError`                |
| Iteration      | `for(auto&)`             | `for x in`                         |
| Slice / view   | Manual                   | Built-in syntax `[start:end:step]` |
| Fixed sequence | `std::array`, `pair`     | `tuple`                            |
| Comprehension  | N/A                      | `[expr for x in seq if cond]`      |

---

## 🚀 Next Step

You’re now fluent with Python’s most versatile container.
Next up:

### 👉 **Module 4 — Functions as First-Class Objects**

We’ll cover:

* def vs lambda
* positional / keyword arguments
* default mutable argument trap
* returning functions, passing functions (callbacks)
* decorators preview

Would you like me to continue directly with **Module 4**?
