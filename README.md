# Longest Valid Parentheses

## Problem Statement

Given a string containing only the characters `'('` and `')'`, return the length of the longest valid (well-formed) parentheses substring.

### Examples

#### Example 1

**Input**
```text
(()
```

**Output**
```text
2
```

**Explanation**

The longest valid parentheses substring is:

```text
()
```

---

#### Example 2

**Input**
```text
)()())
```

**Output**
```text
4
```

**Explanation**

The longest valid parentheses substring is:

```text
()()
```

---

#### Example 3

**Input**
```text

```

**Output**
```text
0
```

---

## Approach

The solution uses a **stack-based approach** to efficiently determine the longest valid parentheses substring.

### Algorithm

1. Initialize a stack with `-1`.
2. Traverse the string from left to right.
3. If the current character is `'('`, push its index onto the stack.
4. If the current character is `')'`:
   - Pop the top element from the stack.
   - If the stack becomes empty, push the current index.
   - Otherwise, calculate the length of the current valid substring using the current index and the new top of the stack.
5. Keep track of the maximum valid substring length.
6. Return the maximum length.

---

## Time Complexity

```text
O(n)
```

where **n** is the length of the input string.

---

## Space Complexity

```text
O(n)
```

because the stack stores indices of parentheses.

---

## Requirements

- Python 3.x

---

## Project Structure

```text
Moglix_Assignment/
│── longest_valid_parentheses.py
│── README.md
│── output.png
```

---

## How to Run

Clone the repository:

```bash
git clone https://github.com/<your-username>/Longest-Valid-Parentheses.git
```

Navigate to the project directory:

```bash
cd Longest-Valid-Parentheses
```

Run the program:

```bash
python longest_valid_parentheses.py
```

Enter the parentheses string when prompted.

---

# Sample Output

### Test Case 1

**Input**

```text
(()
```

**Output**

```text
2
```

---

### Test Case 2

**Input**

```text
)()())
```

**Output**

```text
4
```

---

### Test Case 3

**Input**

```text

```

**Output**

```text
0
```

---

### Test Case 4

**Input**

```text
((()))
```

**Output**

```text
6
```

---

### Test Case 5

**Input**

```text
()(()())
```

**Output**

```text
8
```

---

### Test Case 6

**Input**

```text
(()()))()()(())
```

**Output**

```text
8
```

---

## Sample Execution

```text
Enter parentheses string: (()
Output: 2

Enter parentheses string: )()())
Output: 4

Enter parentheses string:
Output: 0

Enter parentheses string: ((()))
Output: 6

Enter parentheses string: ()(()())
Output: 8

Enter parentheses string: (()()))()()(())
Output: 8
```

If you include a screenshot of the program output, save it as **output.png** and add the following line below.

```markdown
## Output Screenshot

![Program Output](output.png)
```

---

## Author

**Pritam Ghosh**
