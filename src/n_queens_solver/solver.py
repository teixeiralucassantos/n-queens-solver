"""N-Queens via backtracking with O(1) conflict checks: one queen
per row by construction (so rows never need checking), plus a set
each for occupied columns and occupied diagonals, instead of
rescanning the whole board on every placement attempt."""

from __future__ import annotations

__all__ = ["count_solutions", "solve_all", "solve_one"]


def _backtrack(
    n: int,
    row: int,
    columns: set[int],
    diagonals: set[int],
    anti_diagonals: set[int],
    placement: list[int],
    solutions: list[tuple[int, ...]],
    stop_after_first: bool,
) -> bool:
    """Returns True once a solution has been found AND the caller
    only wanted the first one - that's the signal to unwind
    immediately without exploring any further branches."""
    if row == n:
        solutions.append(tuple(placement))
        return stop_after_first

    for col in range(n):
        # A diagonal (top-left to bottom-right) is identified by the
        # constant difference row - col shared by every square on
        # it; an anti-diagonal (top-right to bottom-left) by the
        # constant sum row + col. Two queens conflict diagonally
        # exactly when they share one of these two identifiers.
        diag = row - col
        anti_diag = row + col
        if col in columns or diag in diagonals or anti_diag in anti_diagonals:
            continue

        columns.add(col)
        diagonals.add(diag)
        anti_diagonals.add(anti_diag)
        placement.append(col)

        done = _backtrack(
            n, row + 1, columns, diagonals, anti_diagonals,
            placement, solutions, stop_after_first,
        )

        placement.pop()
        columns.discard(col)
        diagonals.discard(diag)
        anti_diagonals.discard(anti_diag)

        if done:
            return True

    return False


def solve_all(n: int) -> list[tuple[int, ...]]:
    """Every solution, each as a tuple where index = row and
    value = column of that row's queen. n=0 has exactly one (trivial,
    empty) solution; n in {2, 3} have none."""
    if n < 0:
        raise ValueError("n must be non-negative")
    solutions: list[tuple[int, ...]] = []
    if n == 0:
        return [()]
    _backtrack(n, 0, set(), set(), set(), [], solutions, stop_after_first=False)
    return solutions


def solve_one(n: int) -> tuple[int, ...] | None:
    """The first solution found, or None if none exists - avoids the
    cost of enumerating every solution when only one is needed."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return ()
    solutions: list[tuple[int, ...]] = []
    _backtrack(n, 0, set(), set(), set(), [], solutions, stop_after_first=True)
    return solutions[0] if solutions else None


def count_solutions(n: int) -> int:
    return len(solve_all(n))
