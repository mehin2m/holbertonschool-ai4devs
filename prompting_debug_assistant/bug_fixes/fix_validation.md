# Fix Validation

Each fixed file was executed and its real output was compared with the expected output.

## Bug 1 – bug1_fixed.py
- **Input**: [1,2,3,4,5] with n=2, then n=5
- **Expected Output**: [4, 5] [1, 2, 3, 4, 5]
- **Actual Output**: [4, 5] [1, 2, 3, 4, 5] ✔
- **Result**: ✔ Fix works as expected.

## Bug 2 – bug2_fixed.js
- **Input**: [2,4,-6,6], then []
- **Expected Output**: 4 0
- **Actual Output**: 4 0 ✔
- **Result**: ✔ Fix works as expected.

## Bug 3 – bug3_fixed.py
- **Input**: user ids 1, 3 and 2 (no email key)
- **Expected Output**: a@example.com None None
- **Actual Output**: a@example.com None None ✔
- **Result**: ✔ Fix works as expected.

## Bug 4 – bug4_fixed.c
- **Input**: {1,2,3,4}
- **Expected Output**: 10
- **Actual Output**: 10 ✔
- **Result**: ✔ Fix works as expected.

## Bug 5 – bug5_fixed.py
- **Input**: "3,7,5", then "9,10,2"
- **Expected Output**: 7 10
- **Actual Output**: 7 10 ✔
- **Result**: ✔ Fix works as expected.

## Manual tweaks
- Bug 1: none, the AI fix worked as suggested.
- Bug 2: added a return of 0 when there are no positive numbers.
- Bug 3: none, the AI fix worked as suggested.
- Bug 4: none, only the missing semicolon was added.
- Bug 5: used a list comprehension to convert scores to int.
