# Mistakes log

Add an entry whenever you get stuck, need a hint, get a wrong answer, or go over time
(15 min for easy, 30 min for medium). Write it straight after the problem, while it's fresh.
Spend 5 minutes at most. Short phrases are fine, and this is for you, not for anyone else.

## How to fill each line
- **Type:** pick one or more: `slip` (I knew it but typed it wrong), `pattern` (I didn't know the idea),
  `edge case` (empty input, duplicates, negatives...), `misread` (solved the wrong problem), `slow` (right, but over time).
- **What went wrong:** the moment it broke. Start with "I ...", e.g. "I checked the wrong variable".
- **Key idea:** the trick the problem needed, in a few words, e.g. "seen-set: check, then add".
- **Next time I will:** one habit you'll do differently. This is the most important line.
- **Redo on:** a date 3-7 days later. When you redo it, write the result after the arrow.

Every Sunday: read the "Next time I will" lines and pick the one that keeps coming back.

## Template (copy for each new entry)

### YYYY-MM-DD · Problem name (Easy/Medium) · mm:ss · hints: yes/no
- **Type:**
- **What went wrong:**
- **Key idea:**
- **Next time I will:**
- **Redo on:** YYYY-MM-DD → result:

---

## Entries

### 2026-12-21 · Contains Duplicate (Easy) · mm:ss · hints: yes
- **Type:** slip
- **What went wrong:**
  1. I started a comment at column 0. The editor's auto-indent followed it, so my `for` loop ended up
     in the class body instead of the method → `SyntaxError: 'return' outside function`.
  2. I wrote `if num in nums` instead of `if num in seen`, so it returned True for every non-empty list
     and failed `[1, 2, 3, 4]`.
- **Key idea:** seen-set: check the set first, then add. O(n) time, O(n) space.
- **Next time I will:** indent comments with the code, and trace one example where the answer is False
  by hand before pressing Run. If only some tests pass, look at what the passing ones have in common.
- **Redo on:** 2026-12-27 → result:
