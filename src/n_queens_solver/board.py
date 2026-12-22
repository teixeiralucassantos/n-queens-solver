"""Rendering and validation helpers for an N-Queens placement."""

from __future__ import annotations

__all__ = ["is_valid_placement", "render_board"]


def is_valid_placement(placement: tuple[int, ...]) -> bool:
    """Independently re-checks a placement for conflicts, scanning
    every pair of queens directly rather than reusing the solver's
    own column/diagonal sets - so this can catch a bug the solver
    itself might have, rather than just agreeing with it by
    construction."""
    n = len(placement)
    for row_a in range(n):
        for row_b in range(row_a + 1, n):
            col_a, col_b = placement[row_a], placement[row_b]
            if col_a == col_b:
                return False
            if abs(row_a - row_b) == abs(col_a - col_b):
                return False
    return True


def render_board(placement: tuple[int, ...]) -> str:
    n = len(placement)
    rows = []
    for row in range(n):
        line = "".join("Q" if col == placement[row] else "." for col in range(n))
        rows.append(line)
    return "\n".join(rows)
