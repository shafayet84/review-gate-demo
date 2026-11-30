# Unit tests for students.py
# pytest runs every function that starts with "test_"

from app.students import average, grade, is_pass


def test_average_normal():
    assert average([50, 60, 70]) == 60


def test_average_empty_list():
    assert average([]) == 0


def test_grade_hd():
    assert grade(90) == "HD"


def test_grade_pass():
    assert grade(55) == "P"


def test_grade_fail():
    assert grade(30) == "F"


def test_grade_wrong_mark():
    assert grade(150) == "Invalid"


def test_is_pass():
    assert is_pass(50) is True
    assert is_pass(49) is False
