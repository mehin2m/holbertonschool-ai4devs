# Reflection on AI-Assisted Debugging

## Introduction
In this project I used an AI assistant to find, explain and fix five bugs in Python, JavaScript and C snippets, then documented the process. I also used it to help with Git and with the automatic submission checks. The goal was to judge how useful AI really is when debugging, not only whether it can fix code.

## AI Strengths
The AI was fastest on bugs with a clear, local cause. Bug 4 (a missing semicolon in C) and Bug 3 (a `KeyError` from `user["email"]`) were solved in one step, with the right fix: `user.get("email")`. Bug 1 and Bug 5 were also easy. The AI spotted that `range(start, len(items) - 1)` skips the last index, and that `split(",")` returns strings, so `"9" > "10"` is `True`. Its short explanations helped me understand the root cause instead of just copying a fix. Bug 2 was the most interesting: the AI found both problems, `count++` outside the `if` and `NaN` on an empty array.

## AI Weaknesses
The AI was weaker on problems that depended on context it could not see. When the submission checker kept failing, it first guessed that the output was being cut off. That was wrong. It could not see my folder, so it did not know which file the checker was reading, or that a compiled `bug4_fixed.exe` had been committed by mistake. It also does not run code unless asked, so its "fix works" statements were only expectations until I tested them. Its tone was equally confident whether it was right or guessing, which is a real risk.

## Human Role
Human work was critical in three places. First, running the code myself: I trusted a fix only after seeing real output such as `[4, 5]` and `10`. Second, locating the real problem: a `grep` for the broken text showed that the checker read `bug_descriptions.md`, not the file I had edited. Third, reading terminal output carefully: I noticed typos like `git add.` and a misspelled file name, and the unwanted `.exe` in the repository. Judgement was also mine: deciding that an empty array should return `0` instead of `NaN` is a design choice, not a fact the AI can know.

## Trust Level
I trust the AI about 80% for small, isolated bugs and much less for environment or workflow problems. Any suggestion is trusted only after a test.

## Conclusion
AI made the code debugging faster, because diagnosis took seconds. It made the surrounding process slower when its guesses were wrong. In real work, AI is best used as a quick second reader that proposes causes and fixes, while the human supplies context, runs tests, and decides what counts as correct.
