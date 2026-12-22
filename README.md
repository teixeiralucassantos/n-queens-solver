# n-queens-solver

An N-Queens solver via backtracking with O(1) conflict checks per
placement attempt, instead of rescanning the whole board - built
from scratch to find all solutions, just the first one, or only a
count.

## Decisions worth knowing

- **One queen per row by construction, so rows never need
  checking.** The search places exactly one queen per row and moves
  to the next; only columns and diagonals can possibly conflict.
- **A diagonal is identified by the constant `row - col` shared by
  every square on it, and an anti-diagonal by the constant
  `row + col`.** Two queens conflict diagonally exactly when they
  share one of these two values - tracking both as sets turns every
  placement check into three O(1) set lookups instead of an O(n)
  scan of already-placed queens.
- **`solve_one` shares the exact same backtracking function as
  `solve_all`**, via a `stop_after_first` flag that makes the
  recursion unwind immediately once one full solution is found -
  rather than maintaining a second, separately-written search that
  could drift out of sync with the first and hide a bug one has that
  the other doesn't.
- **`is_valid_placement` is a completely independent, brute-force
  pairwise check** (comparing every pair of queens directly) used in
  tests and the demo to verify the solver's output - deliberately
  not reusing the solver's own column/diagonal sets, so it can catch
  a bug in the solver rather than just agreeing with it by
  construction.

## Usage

```python
from n_queens_solver import solve_one, solve_all, count_solutions, render_board

count_solutions(8)      # 92
solution = solve_one(8)  # e.g. (0, 4, 7, 5, 2, 6, 1, 3)
print(render_board(solution))
```

## Tests

`pytest` (23 tests) plus an end-to-end demo: rendering and validating
a real 8-queens solution, confirming the solution counts for n=4..8
match the well-known sequence (2, 10, 4, 40, 92), and verifying all
92 solutions for the classic 8x8 board are pairwise distinct and
independently valid.

- `test_matches_the_known_sequence` is parametrized across every
  small n with a documented expected count (OEIS A000170) - the
  strongest available correctness check for a search like this.
- The demo's 92-solutions sweep is a larger-scale version of
  `test_no_duplicate_solutions_are_returned` and
  `test_every_returned_solution_is_independently_valid`.

## Known limitations

- No support for additional constraints beyond the classic rules
  (pre-placed queens, non-square boards, or already-forbidden
  squares).
- `solve_all` holds every solution in memory at once; for much larger
  n (the solution count grows extremely fast past n=15 or so) that
  could become a real memory concern, though this implementation
  makes no attempt to stream or limit results.
