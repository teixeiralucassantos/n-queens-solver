import pytest

from n_queens_solver import count_solutions, is_valid_placement, solve_all, solve_one


class TestKnownSolutionCounts:
    """The number of solutions for small n is a well-known sequence
    (OEIS A000170) - matching it exactly is the strongest available
    correctness check for a backtracking search like this."""

    @pytest.mark.parametrize(
        "n, expected",
        [(0, 1), (1, 1), (2, 0), (3, 0), (4, 2), (5, 10), (6, 4), (7, 40), (8, 92)],
    )
    def test_matches_the_known_sequence(self, n, expected):
        assert count_solutions(n) == expected


class TestSolveAll:
    def test_negative_n_raises(self):
        with pytest.raises(ValueError):
            solve_all(-1)

    def test_n_with_no_solution_returns_an_empty_list(self):
        assert solve_all(2) == []
        assert solve_all(3) == []

    def test_n_zero_returns_a_single_trivial_solution(self):
        assert solve_all(0) == [()]

    def test_every_returned_solution_is_independently_valid(self):
        for solution in solve_all(6):
            assert is_valid_placement(solution)

    def test_solutions_have_one_queen_per_row_with_a_valid_column(self):
        n = 5
        for solution in solve_all(n):
            assert len(solution) == n
            assert all(0 <= col < n for col in solution)

    def test_no_duplicate_solutions_are_returned(self):
        solutions = solve_all(6)
        assert len(solutions) == len(set(solutions))


class TestSolveOne:
    def test_negative_n_raises(self):
        with pytest.raises(ValueError):
            solve_one(-1)

    def test_n_with_no_solution_returns_none(self):
        assert solve_one(2) is None
        assert solve_one(3) is None

    def test_n_zero_returns_the_trivial_empty_solution(self):
        assert solve_one(0) == ()

    def test_returns_a_valid_solution_when_one_exists(self):
        solution = solve_one(8)
        assert solution is not None
        assert is_valid_placement(solution)
        assert len(solution) == 8


class TestIsValidPlacement:
    def test_two_queens_in_the_same_column_are_invalid(self):
        assert not is_valid_placement((0, 0))

    def test_two_queens_on_a_shared_diagonal_are_invalid(self):
        assert not is_valid_placement((0, 1))  # row0/col0 and row1/col1 - same diagonal

    def test_a_known_good_four_queens_solution_is_valid(self):
        assert is_valid_placement((1, 3, 0, 2))

    def test_empty_placement_is_trivially_valid(self):
        assert is_valid_placement(())
