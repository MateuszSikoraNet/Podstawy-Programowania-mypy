"""Tests of the Gradebook class.

These tests describe how the class must behave. Do not change them:
after fixing the code they must still pass.
"""

import pytest

from gradebook import Gradebook


@pytest.fixture
def gradebook() -> Gradebook:
    """A gradebook with grades from two subjects."""
    book = Gradebook("Jan Kowalski")
    book.add_grade("math", 5)
    book.add_grade("math", 4)
    book.add_grade("physics", 3)
    book.add_grade("physics", 3.5)
    book.add_grade("physics", 2)
    return book


class TestInit:
    """The constructor."""

    def test_stores_student_name(self) -> None:
        assert Gradebook("Jan Kowalski").student_name == "Jan Kowalski"

    def test_new_gradebook_is_empty(self) -> None:
        assert Gradebook("Jan Kowalski").subjects() == []

    @pytest.mark.parametrize("name", ["", "   "])
    def test_blank_name_raises_value_error(self, name: str) -> None:
        with pytest.raises(ValueError):
            Gradebook(name)

    def test_gradebooks_do_not_share_grades(self) -> None:
        first = Gradebook("Jan Kowalski")
        second = Gradebook("Anna Nowak")
        first.add_grade("math", 5)
        assert second.subjects() == []


class TestAddGrade:
    """Adding grades."""

    @pytest.mark.parametrize("grade", [2, 3, 3.5, 4, 4.5, 5])
    def test_allowed_grade_is_stored(self, grade: float) -> None:
        book = Gradebook("Jan Kowalski")
        book.add_grade("math", grade)
        assert book.grades_for("math") == [grade]

    @pytest.mark.parametrize("grade", [0, 1, 2.5, 5.5, 6, -3])
    def test_not_allowed_grade_raises_value_error(self, grade: float) -> None:
        book = Gradebook("Jan Kowalski")
        with pytest.raises(ValueError):
            book.add_grade("math", grade)

    def test_not_allowed_grade_is_not_stored(self) -> None:
        book = Gradebook("Jan Kowalski")
        with pytest.raises(ValueError):
            book.add_grade("math", 6)
        assert book.subjects() == []

    def test_grades_keep_the_order_of_adding(self) -> None:
        book = Gradebook("Jan Kowalski")
        book.add_grade("math", 4)
        book.add_grade("math", 2)
        book.add_grade("math", 5)
        assert book.grades_for("math") == [4, 2, 5]


class TestSubjects:
    """The list of subjects."""

    def test_subjects_are_sorted(self) -> None:
        book = Gradebook("Jan Kowalski")
        book.add_grade("physics", 4)
        book.add_grade("biology", 3)
        book.add_grade("math", 5)
        assert book.subjects() == ["biology", "math", "physics"]

    def test_subject_is_listed_once(self, gradebook: Gradebook) -> None:
        assert gradebook.subjects() == ["math", "physics"]


class TestGradesFor:
    """The grades of one subject."""

    def test_returns_grades_of_the_subject(self, gradebook: Gradebook) -> None:
        assert gradebook.grades_for("physics") == [3, 3.5, 2]

    def test_unknown_subject_has_no_grades(self, gradebook: Gradebook) -> None:
        assert gradebook.grades_for("history") == []

    def test_returns_a_copy(self, gradebook: Gradebook) -> None:
        grades = gradebook.grades_for("math")
        grades.append(2)
        assert gradebook.grades_for("math") == [5, 4]


class TestAverage:
    """Averages."""

    def test_average_of_a_subject(self, gradebook: Gradebook) -> None:
        assert gradebook.average("math") == pytest.approx(4.5)

    def test_average_of_all_grades(self, gradebook: Gradebook) -> None:
        # (5 + 4 + 3 + 3.5 + 2) / 5 = 17.5 / 5 = 3.5
        assert gradebook.average() == pytest.approx(3.5)

    def test_average_of_unknown_subject_is_none(
        self, gradebook: Gradebook
    ) -> None:
        assert gradebook.average("history") is None

    def test_average_of_empty_gradebook_is_none(self) -> None:
        assert Gradebook("Jan Kowalski").average() is None

    def test_average_does_not_change_grades(
        self, gradebook: Gradebook
    ) -> None:
        gradebook.average()
        gradebook.average("math")
        assert gradebook.grades_for("math") == [5, 4]
        assert gradebook.grades_for("physics") == [3, 3.5, 2]


class TestHasPassed:
    """Passing a subject (average at least 3.0)."""

    def test_passed_when_average_is_above_three(
        self, gradebook: Gradebook
    ) -> None:
        assert gradebook.has_passed("math") is True

    def test_failed_when_average_is_below_three(
        self, gradebook: Gradebook
    ) -> None:
        # (3 + 3.5 + 2) / 3 = 2.83...
        assert gradebook.has_passed("physics") is False

    def test_passed_when_average_is_exactly_three(self) -> None:
        book = Gradebook("Jan Kowalski")
        book.add_grade("math", 2)
        book.add_grade("math", 4)
        assert book.has_passed("math") is True

    def test_not_passed_without_grades(self, gradebook: Gradebook) -> None:
        assert gradebook.has_passed("history") is False


class TestBestSubject:
    """The subject with the highest average."""

    def test_best_subject(self, gradebook: Gradebook) -> None:
        assert gradebook.best_subject() == "math"

    def test_best_subject_on_a_tie_is_first_alphabetically(self) -> None:
        book = Gradebook("Jan Kowalski")
        book.add_grade("physics", 4)
        book.add_grade("biology", 4)
        assert book.best_subject() == "biology"

    def test_best_subject_of_empty_gradebook_is_none(self) -> None:
        assert Gradebook("Jan Kowalski").best_subject() is None


class TestSummary:
    """The text report."""

    def test_summary(self, gradebook: Gradebook) -> None:
        assert gradebook.summary() == (
            "Student: Jan Kowalski\n"
            "math: 4.50\n"
            "physics: 2.83\n"
            "Overall: 3.50"
        )

    def test_summary_of_empty_gradebook(self) -> None:
        assert Gradebook("Jan Kowalski").summary() == (
            "Student: Jan Kowalski\n"
            "Overall: -"
        )
