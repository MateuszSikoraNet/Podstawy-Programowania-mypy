"""A gradebook that stores one student's grades, grouped by subject."""

ALLOWED_GRADES = (2.0, 3.0, 3.5, 4.0, 4.5, 5.0)
PASSING_GRADE = 3.0


class Gradebook:
    """Grades of one student, grouped by subject."""

    def __init__(self, student_name):
        """Create an empty gradebook. The name must not be blank."""
        if not student_name.strip():
            raise ValueError("Student name must not be empty.")
        self.student_name = student_name
        self._grades = {}

    def add_grade(self, subject: str, grade: int) -> None:
        """Add a grade. Only the grades from ALLOWED_GRADES are accepted."""
        if grade not in ALLOWED_GRADES:
            raise ValueError(f"Grade {grade} is not allowed.")
        self._grades.setdefault(subject, []).append(grade)

    def subjects(self) -> list:
        """Return the subjects that have at least one grade, sorted."""
        return sorted(self._grades)

    def grades_for(self, subject: str) -> list[int]:
        """Return a copy of the grades of the subject."""
        return list(self._grades.get(subject, []))

    def average(self, subject: str = None) -> float:
        """Return the average of one subject, or of all grades if no subject.

        Return None when there are no grades to average.
        """
        total = 0
        count = 0
        for name in self.subjects():
            if subject is None or name == subject:
                for grade in self.grades_for(name):
                    total += grade
                    count += 1
        if count == 0:
            return None
        return total / count

    def has_passed(self, subject):
        """Return True if the subject average is at least PASSING_GRADE."""
        subject_average = self.average(subject)
        return bool(subject_average) and subject_average >= PASSING_GRADE

    def best_subject(self) -> str:
        """Return the subject with the highest average.

        On a tie return the first one alphabetically. None if no grades.
        """
        if not self.subjects():
            return None
        return max(self.subjects(), key=self.average)

    def summary(self):
        """Return a report: the name, every subject average and the overall."""
        lines = [f"Student: {self.student_name}"]
        for subject in self.subjects():
            lines.append(f"{subject}: {self.average(subject):.2f}")
        overall = self.average()
        lines.append("Overall: " + (f"{overall:.2f}" if overall else "-"))
        return "\n".join(lines)
