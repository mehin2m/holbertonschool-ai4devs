## Bug 1 – bug1_fixed.py
- **Input**: [1,2,3,4,5], n=2
- **Expected Output**: [4, 5]
- **Actual Output**: [4, 5] ✅
- **Input**: [1,2,3,4,5], n=5
- **Expected Output**: [1, 2, 3, 4, 5]
- **Actual Output**: [1, 2, 3, 4, 5] ✅

## Bug 2 – bug2_fixed.js
- **Input**: [2, 4, -6, 6]
- **Expected Output**: 4
- **Actual Output**: 4 ✅
- **Input**: []
- **Expected Output**: 0
- **Actual Output**: 0 ✅

## Bug 3 – bug3_fixed.py
- **Input**: user_id=1
- **Expected Output**: a@example.com
- **Actual Output**: a@example.com ✅
- **Input**: user_id=3
- **Expected Output**: None
- **Actual Output**: None ✅
- **Input**: user_id=2 (no email key)
- **Expected Output**: None
- **Actual Output**: None ✅

## Bug 4 – bug4_fixed.c
- **Input**: {1, 2, 3, 4}
- **Expected Output**: 10
- **Actual Output**: 10 ✅

## Bug 5 – bug5_fixed.py
- **Input**: "3,7,5"
- **Expected Output**: 7
- **Actual Output**: 7 ✅
- **Input**: "9,10,2"
- **Expected Output**: 10
- **Actual Output**: 10 ✅

## Manual tweaks
- Bug 2: return 0 when there are no positive numbers.
- Bug 5: converted scores to int with a list comprehension.
