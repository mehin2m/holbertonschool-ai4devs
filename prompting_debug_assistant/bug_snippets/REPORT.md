## Bug 1 – bug1.py
Intended Behavior: Return the last n items of a list.
Issue Type: Off-by-one error.
Notes: The loop stops at len(items) - 1, so the last item is always skipped.

## Bug 2 – bug2.js
Intended Behavior: Return the average of the positive numbers in an array.
Issue Type: Logical error.
Notes: count is incremented for every number, not only positive ones. An empty array also returns NaN.

## Bug 3 – bug3.py
Intended Behavior: Return the email of a user by id, or None if not found.
Issue Type: Runtime exception.
Notes: User 2 has no email key, so user["email"] raises a KeyError.

## Bug 4 – bug4.c
Intended Behavior: Return the sum of the elements of an integer array.
Issue Type: Syntax error.
Notes: Missing semicolon after int total = 0, so the code does not compile.

## Bug 5 – bug5.py
Intended Behavior: Return the highest score from a comma-separated string of numbers.
Issue Type: Logical error.
Notes: split(",") returns strings, so scores are compared alphabetically and "9" > "10" is True.
