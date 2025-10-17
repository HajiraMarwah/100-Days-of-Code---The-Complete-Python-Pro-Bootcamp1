# 🐍 Introduction to Python and Variables

## 📘 What is Python?

**Python** is a high-level, interpreted, general-purpose programming language known for its readability and simplicity. It's widely used in:

- Web development
- Data science
- Machine learning
- Automation
- Software development

---

## 🧮 What is a Variable?

A **variable** in Python is a **named location** used to store data in memory. It acts as a **label** for a value.

### ✅ Example

```python
x = 10
name = "Alice"
pi = 3.14
```
In the above code:
  - x stores the integer 10
  - name stores the string "Alice"
  - pi stores the float 3.14
You can use variables to store any data type — numbers, strings, lists, dictionaries, etc.

## Variable Naming Rules
In Python, variable names:
**✅Must:**
  - Begin with a letter (A-Z, a-z) or an underscore (_)
  - Be followed by letters, numbers, or underscores
  - Be case-sensitive (name and Name are different)

**❌Cannot:**
   - Start with a number (e.g., 1value is invalid)
   - Contain spaces or special characters (@, $, %, etc.)
   - Use Python reserved keywords (like for, while, class, etc.)


## Valid vs Invalid Variable Names
| Valid    | Invalid      | Reason                    |
| -------- | ------------ | ------------------------- |
| `name`   | `1name`      | Starts with a number      |
| `_value` | `first-name` | Contains a hyphen         |
| `user1`  | `user name`  | Contains a space          |
| `Age`    | `for`        | `for` is a Python keyword |

## Best Practices
   - Use descriptive names: total_price is better than tp
   - Use snake_case for variable names: user_age, file_path
   - Avoid using single-letter names (unless in loops or quick scripts)