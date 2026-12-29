## Bug 1 – bug1.py
**AI Diagnosis**: The loop ends at `len(items) - 1`, so the last element is never added (off-by-one error).
**Suggested Fix**: Change to `range(start, len(items))`.
**Alternative Fixes Tested**: `return items[-n:]` also works, but returns the whole list when n = 0.
**Result**: Main fix works as expected. Output is [4, 5] and [1, 2, 3, 4, 5].

## Bug 2 – bug2.js
**AI Diagnosis**: `count++` runs for every number, not only positive ones, so the average is wrong. An empty array divides 0 by 0 and gives NaN.
**Suggested Fix**: Move `count++` inside the `if (num > 0)` block and use `return count === 0 ? 0 : sum / count;`.
**Alternative Fixes Tested**: Filter first with `numbers.filter(n => n > 0)`, then average. Same result.
**Result**: Fix works as expected. Output is 4 and 0.

## Bug 3 – bug3.py
**AI Diagnosis**: User 2 has no `"email"` key, so `user["email"]` raises KeyError.
**Suggested Fix**: Use `return user.get("email")`.
**Alternative Fixes Tested**: try/except KeyError returning None. Also works, but longer.
**Result**: Fix works as expected. Output is a@example.com, None, None.

## Bug 4 – bug4.c
**AI Diagnosis**: Missing semicolon after `int total = 0`, so the code does not compile.
**Suggested Fix**: Write `int total = 0;`.
**Alternative Fixes Tested**: None.
**Result**: Fix works as expected. It compiles and prints 10.

## Bug 5 – bug5.py
**AI Diagnosis**: `split(",")` returns strings, so comparison is alphabetical and "9" > "10" is True.
**Suggested Fix**: Convert with `int(score)` before comparing (also `best = int(scores[0])`).
**Alternative Fixes Tested**: `return max(map(int, scores))`. Also works.
**Result**: Fix works as expected. Output is 7 and 10.
