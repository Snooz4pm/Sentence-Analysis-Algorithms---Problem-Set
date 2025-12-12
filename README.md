

---

# Sum of Distinct Elements Algorithm

This repository contains a Python implementation of an algorithm that computes the sum of **distinct elements** from two sets (arrays). It follows the specifications of the checkpoint assignment, using arrays and nested loops without shortcuts.

---

## Problem Description

Given two sets of elements, find the sum of all elements that are present **in only one of the two sets** (distinct elements).

**Example:**

```
Set 1: [3, 1, 7, 9]
Set 2: [2, 4, 1, 9, 3]
Distinct elements: 4, 7, 2
Sum: 13
```

---

## Algorithm Approach

1. **Initialize sum = 0**
2. **Compare each element of Set 1 with Set 2**

   * If an element from Set 1 is not in Set 2, add it to the sum.
3. **Compare each element of Set 2 with Set 1**

   * If an element from Set 2 is not in Set 1, add it to the sum.
4. Return the total sum of all distinct elements.

**Key Features:**

* Uses **arrays** (Python lists)
* Uses **nested loops** to check for distinct elements
* No Python shortcuts or built-in set operations

---

## Python Implementation

```python
def sum_distinct(set1, set2):
    sum_result = 0

    # Elements in set1 not in set2
    for i in range(len(set1)):
        found = False
        for j in range(len(set2)):
            if set1[i] == set2[j]:
                found = True
        if not found:
            sum_result += set1[i]

    # Elements in set2 not in set1
    for i in range(len(set2)):
        found = False
        for j in range(len(set1)):
            if set2[i] == set1[j]:
                found = True
        if not found:
            sum_result += set2[i]

    return sum_result
```

---

## Example Usage

```python
set1 = [3, 1, 7, 9]
set2 = [2, 4, 1, 9, 3]

result = sum_distinct(set1, set2)
print("Sum of distinct elements:", result)  # Output: 13
```

---

## Features

* Simple and readable implementation
* Works for any numeric lists
* Uses arrays and nested loops as required by the assignment

---

This README is ready to include in a **GitHub repository** for Problem 1.

If you want, I can also **generate a matching PDF version** of this README ready for RESP submission.

Do you want me to do that?
