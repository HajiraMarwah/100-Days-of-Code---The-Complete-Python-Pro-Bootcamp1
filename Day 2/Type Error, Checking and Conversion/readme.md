# 🧪 TypeError, Type Checking & Type Conversion in Python

Understanding types is essential for writing robust and bug-free Python code. This guide explains:

- What is a `TypeError`
- How to check types using `type()`
- How to convert between types (Type Conversion)

---

## ❗ TypeError

A **`TypeError`** occurs when an operation or function is applied to an object of inappropriate type.

### 🔍 Example

```python
a = "5"
b = 2
result = a + b  # ❌ TypeError: can only concatenate str (not "int") to str
```
Here, Python cannot add a string (a) and an integer (b) directly.

## Type Checking

Use the type() function to check the type of any variable.

 **Example**
 ```python
x = 10
print(type(x))        # <class 'int'>

y = "Hello"
print(type(y))        # <class 'str'>

```
You can also check if a variable is a certain type using isinstance():
```python
if isinstance(x, int):
    print("x is an integer")

```
## Type Conversion (Type Casting)

Python provides built-in functions to convert data from one type to another.

## 📋 Conversion Table

| Function      | Converts To | Example                            | Output           |
|---------------|-------------|------------------------------------|------------------|
| `int(x)`      | Integer     | `int("10")`                        | `10`             |
|               |             | `int(3.9)`                         | `3`              |
| `float(x)`    | Float       | `float("3.14")`                    | `3.14`           |
|               |             | `float(10)`                        | `10.0`           |
| `str(x)`      | String      | `str(100)`                         | `"100"`          |
|               |             | `str(True)`                        | `"True"`         |
| `bool(x)`     | Boolean     | `bool(0)`                          | `False`          |
|               |             | `bool("text")`                     | `True`           |
| `list(x)`     | List        | `list("abc")`                      | `['a', 'b', 'c']`|
|               |             | `list((1, 2))`                     | `[1, 2]`         |
| `tuple(x)`    | Tuple       | `tuple([1, 2, 3])`                 | `(1, 2, 3)`      |
| `set(x)`      | Set         | `set([1, 2, 2, 3])`                | `{1, 2, 3}`      |
| `dict(x)`     | Dictionary  | `dict([("a", 1), ("b", 2)])`       | `{'a': 1, 'b': 2}`|

**Example**
```python
a = "10"
b = 5

# Convert 'a' to int before adding
result = int(a) + b
print(result)  # ✅ 15

```
**Notes**
1. Not all conversions are possible. Trying to convert an invalid string to an integer will raise a ValueError:
```python
int("hello")  # ❌ ValueError

```
2. Always validate or handle exceptions when doing type conversions to avoid crashes.

## Summary
  1. TypeError occurs when you perform operations on incompatible types.
  2. Use type() and isinstance() for type checking.
  3. Use built-in functions like int(), str(), float() for type conversion.