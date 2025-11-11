# 🦆 **Module 5 – Duck Typing and Polymorphism**

---

## 🎯 **Learning Goals**

By the end of this module, you’ll be able to:

* Understand **dynamic vs static typing** at the polymorphism level.
* Write flexible code using **“duck typing”** — behavior-based, not inheritance-based.
* Implement **abstract base classes** when you need explicit contracts.
* Recognize how **interfaces** are modeled differently in Python than in C++.

---

## 🧩 1. The Philosophy of “Duck Typing”

> “If it walks like a duck and quacks like a duck — it’s a duck.”

Python focuses on **what an object can do**, not **what type it declares**.

### C++ Polymorphism

```cpp
class Animal {
public:
    virtual void speak() = 0;
};

class Dog : public Animal {
public:
    void speak() override { std::cout << "Woof\n"; }
};
```

### Python Equivalent

```python
class Dog:
    def speak(self): print("Woof")

class Cat:
    def speak(self): print("Meow")

def make_it_speak(animal):
    animal.speak()

make_it_speak(Dog())
make_it_speak(Cat())   # ✅ works fine, no common base class needed
```

No inheritance required — just **shared behavior**.

---

## 🧩 2. Dynamic Dispatch Everywhere

In C++, method dispatch depends on declared base class types and vtables.
In Python, every method call is resolved **at runtime** via attribute lookup.

```python
class Car:
    def move(self): print("Driving")

class Plane:
    def move(self): print("Flying")

def travel(vehicle):
    vehicle.move()

travel(Car())   # Driving
travel(Plane()) # Flying
```

Python will try to find `vehicle.move`.
If it doesn’t exist → `AttributeError`.

---

## 🧩 3. Behavior-Based Polymorphism with `hasattr`

When in doubt, check for capability:

```python
def start(obj):
    if hasattr(obj, "start"):
        obj.start()
    else:
        print("Can't start this object.")
```

Python’s idiom:

> “Easier to ask forgiveness than permission (EAFP).”

Meaning: just *try* the operation and catch the error, rather than pre-checking types.

```python
try:
    obj.start()
except AttributeError:
    print("No start() found")
```

---

## 🧩 4. Structural vs Nominal Typing

| Concept               | C++                                      | Python                      |
| --------------------- | ---------------------------------------- | --------------------------- |
| **Nominal typing**    | Type identity by name (inheritance)      | Only in optional type hints |
| **Structural typing** | via templates and duck typing (indirect) | Default behavior in runtime |
| **Type check time**   | Compile-time                             | Runtime                     |

Python’s `typing` module adds **optional static checks** for structure:

```python
from typing import Protocol

class Flyer(Protocol):
    def fly(self) -> None: ...

class Bird:
    def fly(self): print("Bird flying")

def make_flyer(f: Flyer):
    f.fly()

make_flyer(Bird())  # ✅ passes type check (has fly())
```

This mirrors “concepts” in modern C++.

---

## 🧩 5. Example: Polymorphism Without Inheritance

```python
class TextFile:
    def read(self): return "file content"

class NetworkStream:
    def read(self): return "stream data"

def load_data(source):
    print("Loading:", source.read())

load_data(TextFile())
load_data(NetworkStream())
```

Both work because both implement `read()`.

---

## 🧩 6. Mix-ins and Abstract Base Classes (ABCs)

When you *do* want to enforce an interface contract, Python offers `abc`.

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, r): self.r = r
    def area(self): return 3.14 * self.r**2

c = Circle(2)
print(c.area())
```

If you omit `area()` in a subclass, Python raises a `TypeError` when you try to instantiate it — not at definition time (since Python is dynamic).

---

## 🧩 7. Polymorphism via Duck Typing in Practice

Example — generic data saver:

```python
class JsonSaver:
    def save(self, data): print("Saved JSON:", data)

class CsvSaver:
    def save(self, data): print("Saved CSV:", data)

def persist(saver, data):
    saver.save(data)

persist(JsonSaver(), {"a": 1})
persist(CsvSaver(), ["a,b,c"])
```

Both objects satisfy the same interface *by behavior* — no inheritance or common base needed.

---

## 🧩 8. Dynamic Method Injection

Because classes are mutable, you can even **add methods at runtime** (not possible in C++ without templates or heavy reflection).

```python
class Empty: pass

def hello(self):
    print("Hello dynamic world")

Empty.greet = hello
obj = Empty()
obj.greet()  # works!
```

---

## 🧩 9. Type Checking with `isinstance` vs Duck Typing

* `isinstance(obj, Class)` → explicit type check (rigid)
* `hasattr(obj, "method")` or EAFP → duck typing (flexible)

Pythonic code tends to favor *behavior* checks — unless the interface must be strictly enforced (like public APIs).

---

## 🧩 10. Practical Blend Example

Real-world scenario — file-like objects:

```python
def write_report(f):
    f.write("Report data\n")
    f.flush()

# works for any object implementing .write() and .flush()
with open("out.txt", "w") as fh:
    write_report(fh)

import io
write_report(io.StringIO())   # also works!
```

No inheritance or interface needed — just the right methods.

---

## 🧠 Mini Exercises

1️⃣ Create a `Car` and `Boat` class.
Each implements `move()`.
Write a `start_trip(vehicle)` that works with both (no base class).

2️⃣ Modify your `start_trip` to handle any object missing `move()` using EAFP style (`try/except AttributeError`).

3️⃣ Define an `ABC` class `Sensor` with an abstract `read()` method.
Implement `TempSensor` that returns random readings.

4️⃣ Use `typing.Protocol` to define a `Speakable` interface.
Write a function that takes any `Speakable` and calls `.speak()`.

5️⃣ Add a `fly()` method dynamically to a `Car` object, then call it.

---

## ✅ Summary Table

| Concept                      | C++                        | Python                            |
| ---------------------------- | -------------------------- | --------------------------------- |
| Interface                    | Pure virtual base          | Duck typing (behavior-based)      |
| Inheritance for polymorphism | Required                   | Optional                          |
| Dispatch                     | Compile-time or vtable     | Runtime attribute lookup          |
| Template concepts            | Similar to typing.Protocol | Structural typing                 |
| Type safety                  | Compile-time               | Runtime / optional static         |
| Reflection                   | Limited                    | Built-in (hasattr, getattr, etc.) |

---

## 💡 Key Takeaway

In Python, **polymorphism emerges from behavior, not ancestry**.
This gives flexibility — but you must write tests and clear docstrings to ensure interfaces behave as expected.

---

## 🚀 Next Up:

**Module 6 – Iterators, Generators, and Comprehensions Deep Dive**

You’ll learn:

* The *iterator protocol* (`__iter__`, `__next__`)
* `for` loops under the hood
* How to build generators using `yield`
* Advanced comprehensions and lazy evaluation

Would you like me to continue directly with **Module 6**?
