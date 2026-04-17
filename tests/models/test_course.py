from datetime import date

from ecole.models.course import Course


class DummyTeacher:
    # Double de test minimal pour isoler Course de la vraie classe Teacher
    def __init__(self, name="Teacher Test"):
        self.name = name
        self.courses_teached = []

    def __str__(self):
        return self.name

class DummyStudent:
    # Double de test minimal pour isoler Course de la vraie classe Student
    def __init__(self):
        self.courses_taken = []

def test_course_should_store_initial_values():
    # Arrange
    start_date = date(2026, 4, 1)
    end_date = date(2026, 6, 30)

    # Act
    course = Course(
        name="Python",
        start_date=start_date,
        end_date=end_date
    )

    # Assert
    assert course.name == "Python"
    assert course.start_date == start_date
    assert course.end_date == end_date
    assert course.teacher is None
    assert course.students_taking_it == []


def test_set_teacher_should_assign_teacher_and_add_course_to_teacher():
    # Arrange
    course = Course(
        name="Python",
        start_date=date(2026, 4, 1),
        end_date=date(2026, 6, 30)
    )
    teacher = DummyTeacher(name="Mme Martin")

    # Act
    course.set_teacher(teacher)

    # Assert
    assert course.teacher == teacher
    assert course in teacher.courses_teached


def test_add_student_should_add_student_to_course_and_course_to_student():
    # Arrange
    course = Course(
        name="Python",
        start_date=date(2026, 4, 1),
        end_date=date(2026, 6, 30)
    )
    student = DummyStudent()

    # Act
    course.add_student(student)

    # Assert
    assert student in course.students_taking_it
    assert course in student.courses_taken


def test_course_str_should_return_text_without_teacher_when_no_teacher_is_assigned():
    # Arrange
    course = Course(
        name="Python",
        start_date=date(2026, 4, 1),
        end_date=date(2026, 6, 30)
    )

    # Act
    result = str(course)

    # Assert
    expected_result = "Python (2026-04-01 – 2026-06-30),\npas d'enseignant affecté"
    assert result == expected_result


def test_course_str_should_return_text_with_teacher_when_teacher_is_assigned():
    # Arrange
    course = Course(
        name="Python",
        start_date=date(2026, 4, 1),
        end_date=date(2026, 6, 30)
    )
    teacher = DummyTeacher(name="Mme Martin")
    course.set_teacher(teacher)

    # Act
    result = str(course)

    # Assert
    expected_result = "Python (2026-04-01 – 2026-06-30),\nenseigné par Mme Martin"
    assert result == expected_result

def test_set_teacher_should_remove_course_from_previous_teacher_when_teacher_changes():
    # Arrange : un cours avec un premier enseignant déjà affecté
    course = Course(
        name="Python",
        start_date=date(2026, 4, 1),
        end_date=date(2026, 6, 30)
    )
    first_teacher = DummyTeacher(name="Mme Martin")
    second_teacher = DummyTeacher(name="M. Dupont")

    course.set_teacher(first_teacher)  # type: ignore[arg-type]

    # Vérification intermédiaire : le cours est bien chez le premier enseignant
    assert course.teacher == first_teacher
    assert course in first_teacher.courses_teached

    # Act : on change d'enseignant
    course.set_teacher(second_teacher)

    # Assert : le cours ne doit plus être dans la liste de l'ancien enseignant
    assert course.teacher == second_teacher
    assert course not in first_teacher.courses_teached
    assert course in second_teacher.courses_teached