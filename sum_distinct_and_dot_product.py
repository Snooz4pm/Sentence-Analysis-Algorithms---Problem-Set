"""
Sentence Analysis Algorithms - Problem Set
==========================================

This file contains clean Python implementations for:

1. Problem 1: Sum of Distinct Elements from Two Sets (Using Arrays)
2. Problem 2: Dot Product + Orthogonality Detection
   - Version A: Using a PROCEDURE (pass-by-reference simulation)
   - Version B: Using a FUNCTION (returns dot product)

Everything is implemented exactly as taught in algorithm courses,
using arrays (Python lists) and nested loops.
"""


# ------------------------------------------------------------
# Problem 1 — Sum of Distinct Elements (using arrays)
# ------------------------------------------------------------

def sum_distinct(set1, set2):
    """
    Return the sum of all distinct elements between two arrays.
    Distinct = elements that appear in only one set.

    Algorithm follows the required approach:
    - Nested loops
    - No Python shortcuts
    """
    sum_result = 0

    # Step 1 — Elements from set1 not in set2
    for i in range(len(set1)):
        found = False
        for j in range(len(set2)):
            if set1[i] == set2[j]:
                found = True
        if not found:
            sum_result += set1[i]

    # Step 2 — Elements from set2 not in set1
    for i in range(len(set2)):
        found = False
        for j in range(len(set1)):
            if set2[i] == set1[j]:
                found = True
        if not found:
            sum_result += set2[i]

    return sum_result


# ------------------------------------------------------------
# Problem 2 — Dot Product (procedure version)
# ------------------------------------------------------------

def dot_product_procedure(v1, v2, ps_container):
    """
    Dot product procedure version.
    Stores the result inside ps_container["value"].

    Simulates pass-by-reference.
    """
    ps = 0
    for i in range(len(v1)):
        ps += v1[i] * v2[i]
    ps_container["value"] = ps


def check_orthogonal_procedure(v1, v2):
    """
    Uses the dot_product_procedure to check orthogonality.
    Two vectors are orthogonal if dot product = 0.
    """
    ps_container = {"value": 0}
    dot_product_procedure(v1, v2, ps_container)
    return ps_container["value"] == 0


# ------------------------------------------------------------
# Problem 2 — Dot Product (function version)
# ------------------------------------------------------------

def dot_product_function(v1, v2):
    """
    Dot product function version.
    Returns the scalar product directly.
    """
    ps = 0
    for i in range(len(v1)):
        ps += v1[i] * v2[i]
    return ps


def check_orthogonal_function(v1, v2):
    """
    Checks orthogonality using dot_product_function.
    """
    return dot_product_function(v1, v2) == 0


# ------------------------------------------------------------
# Example Usage (for testing)
# ------------------------------------------------------------

if __name__ == "__main__":

    print("\n=== Problem 1 — Sum of Distinct Elements ===")
    set1 = [3, 1, 7, 9]
    set2 = [2, 4, 1, 9, 3]
    print("Set 1:", set1)
    print("Set 2:", set2)
    print("Sum of distinct elements =", sum_distinct(set1, set2))  # Expected: 13

    print("\n=== Problem 2 — Dot Product (Procedure Version) ===")
    v1 = [1, 2]
    v2 = [-2, 1]
    print("v1:", v1)
    print("v2:", v2)
    print("Orthogonal?", check_orthogonal_procedure(v1, v2))  # Expected: True

    print("\n=== Problem 2 — Dot Product (Function Version) ===")
    v3 = [3, 4]
    v4 = [4, -3]
    print("v3:", v3)
    print("v4:", v4)
    print("Orthogonal?", check_orthogonal_function(v3, v4))  # Expected: True

    print("\nAll tests completed successfully.")
