# 01 - HTTP Basics and Response Filtering

Before reaching for external HTTP libraries or scanners, you need a clean way to represent target data in Python and strip out noisy results. This module covers the core structures and control flow used in almost every quick web-security script.

Run the companion script directly:

```bash
python3 day-01-02-http-response-filtering.py
```

## 1. Storing and Formatting HTTP Data

Security scripts spend most of their time juggling four basic types:

- **Strings (`str`)** for targets, paths, and raw header values.
- **f-strings** for readable, single-line output without messy `+` concatenation.
- **Lists (`list`)** for ordered collections such as ports to check or status codes observed.
- **Dictionaries (`dict`)** for key-value data like HTTP headers.

```python
target = "example.com/login"
ports = [22, 80, 443, 3306, 8080]
headers = {
    "Server": "nginx",
    "Content-Type": "text/html; charset=UTF-8",
    "X-Frame-Options": "DENY",
}

print(f"Target: {target} | Server: {headers['Server']} | Primary port: {ports[1]}")
```

Output:

```text
Target: example.com/login | Server: nginx | Primary port: 80
```

## 2. Triaging Status Codes with Loops and Conditionals

Scanning 500 paths means nothing if your terminal buries the interesting ones in `404` lines. Use a `for` loop with `if` / `elif` / `else` to classify responses and print only what matters.

```python
responses = [
    ("/robots.txt", 200),
    ("/admin", 302),
    ("/config.bak", 403),
    ("/missing-page", 404),
    ("/api/health", 200),
    ("/old-panel", 404),
]

for path, status in responses:
    if status == 200:
        print(f"[INTERESTING - 200 OK] {path}")
    elif status == 302:
        print(f"[CHECK REDIRECT - 302] {path}")
    elif status == 403:
        print(f"[RESTRICTED - 403] {path}")
    elif status == 404:
        continue  # Drop noise
    else:
        print(f"[REVIEW - {status}] {path}")
```

Using `continue` on `404` responses keeps the output short and scannable so real leads jump off the screen.

## 3. Common Pitfalls & Quick Fixes

Small bugs in quick triage scripts waste time and produce misleading output. Keep these five checks handy:

### 1. Matching Outer vs. Inner Quotes in f-Strings

In Python versions before 3.12, reusing the same quote type inside an f-string expression raises a `SyntaxError`. Even on 3.12+, mixing quotes keeps code readable and portable.

```python
# Broken on Python < 3.12
print(f"Server: {headers["Server"]}")

# Fix: alternate double and single quotes
print(f"Server: {headers['Server']}")
```

### 2. List Indices Must Be Integers, Not Strings

Dictionaries look up values by key (often a string). Lists look up items by zero-based integer position. Passing `'0'` instead of `0` raises `TypeError: list indices must be integers or slices, not str`.

```python
ports = [22, 80, 443, 8080]

# Broken: raises TypeError
print(ports['0'])

# Fix: use an integer index
print(ports[0])  # 22
```

### 3. The Indentation Trap in `for` Loops

Python uses indentation to define loop scope. If `print()` is dedented outside the `for` block, the loop finishes silently and prints only the final iteration's value, making it look like your data only had one entry.

```python
codes = [200, 302, 403, 404]

# Broken: only prints 404
for code in codes:
    label = f"Status: {code}"
print(label)

# Fix: keep print() indented inside the loop
for code in codes:
    label = f"Status: {code}"
    print(label)
```

### 4. Assignment (`=`) vs. Equality Comparison (`==`)

A single `=` assigns a value to a variable. A double `==` checks whether two values are equal. Using `=` inside an `if` condition triggers a `SyntaxError`.

```python
status = 200

# Broken: SyntaxError
if status = 200:
    print("OK")

# Fix: use == for comparison
if status == 200:
    print("OK")
```

### 5. Filtering Noisy Responses with `if` / `or` (and When to Use `break`)

Use `or` when you want to match multiple actionable status codes in a single branch. Reserve `break` for cases where you explicitly want to stop at the **first** match (such as verifying whether at least one interesting endpoint exists)—otherwise, you risk skipping valid findings later in the list.

```python
# Match multiple high-value codes without dropping later results
for path, status in responses:
    if status == 200 or status == 302:
        print(f"[ACTIONABLE - {status}] {path}")

# Use break only when the first match answers your question
for path, status in responses:
    if status == 200:
        print(f"First reachable endpoint found: {path}")
        break
```
