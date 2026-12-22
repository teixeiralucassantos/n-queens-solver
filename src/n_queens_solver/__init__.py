"""N-Queens solver via backtracking with diagonal/column pruning."""

from .board import is_valid_placement, render_board
from .solver import count_solutions, solve_all, solve_one

__version__ = "0.1.0"

__all__ = [
    "count_solutions",
    "is_valid_placement",
    "render_board",
    "solve_all",
    "solve_one",
]
