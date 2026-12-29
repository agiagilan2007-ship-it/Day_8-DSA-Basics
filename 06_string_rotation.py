# ============================================================
# File: 06_string_rotation.py
# Topic: Check if one string is a rotation of another
# ============================================================

def is_rotation(s1, s2):
    """
    Checks whether s2 is a rotation of s1.

    Example:
    s1 = "ABCD"
    s2 = "CDAB"  → True (because CDAB is a rotation of ABCD)

    Approach:
    - If lengths are different → False
    - Concatenate s1 with itself → s1 + s1
    - Check if s2 is a substring of (s1 + s1)
    """
    if len(s1) != len(s2):
        return False

    return s2 in (s1 + s1)


print(is_rotation("ABCD", "CDAB"))     # True
print(is_rotation("ABCD", "ACBD"))     # False
print(is_rotation("waterbottle", "erbottlewat"))  # True


# -------------------- Practice Exercise --------------------
# Write a version that also returns the number of rotations needed

def rotation_count(s1, s2):

    if len(s1) != len(s2):
        return -1

    for i in range(len(s1)):

        rotated = s1[i:] + s1[:i]

        if rotated == s2:
            return i

    return -1


print(rotation_count("ABCD", "CDAB"))
print(rotation_count("ABCD", "BCDA"))
print(rotation_count("ABCD", "ABCD"))
print(rotation_count("ABCD", "ACBD"))

# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain the string rotation problem in detail.
Use the code in 06_string_rotation.py.

Please cover:
1. Why does concatenating the string with itself work?
2. Dry run with example "ABCD" and "CDAB"
3. Time and space complexity
4. Edge cases (empty strings, single character, etc.)
5. Is there any other way to solve this problem?
6. Related interview questions
"""
