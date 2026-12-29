## Bug Report – bug1.py
- **File name**: bug1.py (fixed: bug_fixes/bug1_fixed.py)
- **Summary**: Off-by-one error. `last_n_items` skips the last element of the list.
- **Root Cause**: The loop used `range(start, len(items) - 1)`, so the final index was never reached.
- **Resolution**: AI suggestion: change to `range(start, len(items))`. Manual edits: none. The output is now [4, 5] and [1, 2, 3, 4, 5].
- **Lesson Learned**: Check loop boundaries with edge cases such as n equal to the list length.

## Bug Report – bug2.js
- **File name**: bug2.js (fixed: bug_fixes/bug2_fixed.js)
- **Summary**: `averagePositive` returns a wrong average and NaN for an empty array.
- **Root Cause**: `count++` ran for every number, not only positive ones, so negatives were counted in the divisor. With an empty array, 0 / 0 gives NaN.
- **Resolution**: AI suggestion: move `count++` inside the `if (num > 0)` block. Manual edit: added `count === 0 ? 0 : sum / count` to handle no positive numbers. The output is now 4 and 0.
- **Lesson Learned**: Keep counters and sums under the same condition, and always handle the empty-input case.

## Bug Report – bug3.py
- **File name**: bug3.py (fixed: bug_fixes/bug3_fixed.py)
- **Summary**: `get_user_email` raises a KeyError for a user without an email.
- **Root Cause**: `user["email"]` fails when the key is missing, and user 2 has no `email` key.
- **Resolution**: AI suggestion: use `user.get("email")`. Manual edits: none. The output is now a@example.com, None, None.
- **Lesson Learned**: Use `dict.get()` for optional keys instead of direct indexing.

## Bug Report – bug4.c
- **File name**: bug4.c (fixed: bug_fixes/bug4_fixed.c)
- **Summary**: The program does not compile.
- **Root Cause**: Missing semicolon after `int total = 0`.
- **Resolution**: AI suggestion: write `int total = 0;`. Manual edits: none. The program now compiles and prints 10.
- **Lesson Learned**: Read the compiler error line first. Syntax errors are usually one character.

## Bug Report – bug5.py
- **File name**: bug5.py (fixed: bug_fixes/bug5_fixed.py)
- **Summary**: `highest_score` returns the wrong maximum, for example "9" instead of "10".
- **Root Cause**: `split(",")` returns strings, so the comparison is alphabetical, not numeric.
- **Resolution**: AI suggestion: convert scores with `int()` before comparing. Manual edit: used a list comprehension `[int(s) for s in scores_text.split(",")]`. The output is now 7 and 10.
- **Lesson Learned**: Convert input to the correct data type before comparing, especially text parsed from a string.
