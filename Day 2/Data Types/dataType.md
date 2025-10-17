#  Python Data Types

In Python, **data types** define the type of value a variable can hold. Python is **dynamically typed**, meaning you don't need to declare the type explicitly.

##  Basic Data Types

### 1. `int` – Integer
Represents whole numbers (positive, negative, or zero).
```python
x = 10
```
### 2. float – Floating Point

Represents decimal numbers.
```python
pi = 3.14
```
### 3. complex – Complex Numbers

Used for complex math operations.
```python
z = 2 + 3j
```
### 4. bool – Boolean

Represents True or False values.
```python
is_valid = True
```
### 5. str – String

Represents a sequence of Unicode characters.
```python
name = "Python"

```
## Collection Data Types
### 6. list – Ordered, Mutable Collection
```python
fruits = ["apple", "banana", "cherry"]

```
### 7. tuple – Ordered, Immutable Collection
```python
coordinates = (10.0, 20.0)

```
### 8. set – Unordered Collection of Unique Elements
```python
unique_numbers = {1, 2, 3}

```
### 9. dict – Key-Value Pairs
```python
person = {"name": "Alice", "age": 30}

```
## Special Data Type

### 10. NoneType

Represents the absence of a value.
```python
value = None

```
## Type Checking

You can check the type of a variable using the type() function:
```python
type("Hello")  # Output: <class 'str'>

```
## Summary
| Type       | Example            | Description                 |
| ---------- | ------------------ | --------------------------- |
| `int`      | `42`               | Integer number              |
| `float`    | `3.14`             | Decimal number              |
| `complex`  | `1 + 2j`           | Complex number              |
| `bool`     | `True` / `False`   | Boolean value               |
| `str`      | `"Hello"`          | String (text)               |
| `list`     | `[1, 2, 3]`        | Ordered, mutable sequence   |
| `tuple`    | `(1, 2, 3)`        | Ordered, immutable sequence |
| `set`      | `{1, 2, 3}`        | Unordered, unique values    |
| `dict`     | `{"a": 1, "b": 2}` | Key-value pairs             |
| `NoneType` | `None`             | Represents null/empty value |
