## Bug 1 – bug1.py
Intended Behavior: Return the last n items of a list.
Issue Type: Off-by-one error.
Notes: Loop stops at len(items) - 1, skipping the last item.

## Bug 2 – bug2.js
Intended Behavior: Return the average of positive numbers.
Issue Type: Logical error.
Notes: count++ runs for every number; empty array gives NaN.

## Bug 3 – bug3.py
Intended Behavior: Return a user's email by id, or None.
Issue Type: Runtime exception.
Notes: User 2 has no email key, so KeyError is raised.

## Bug 4 – bug4.c
Intended Behavior: Return the sum of an integer array.
Issue Type: Syntax error.
Notes: Missing semicolon after int total = 0.

## Bug 5 – bug5.py
Intended Behavior: Return the highest score from a comma-separated string.
Issue Type: Logical error.
Notes: Scores stay strings, so "9" > "10" is True.
