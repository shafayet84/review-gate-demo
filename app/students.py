# This file has simple functions for student marks.
# The tests in the tests folder check these functions.


def average(marks):
    # If the list is empty, return 0
    if len(marks) == 0:
        return 0
    total = sum(marks)
    return total / len(marks)


def grade(mark):
    # Give a grade for one mark
    if mark < 0 or mark > 100:
        return "Invalid"
    if mark >= 85:
        return "HD"
    if mark >= 75:
        return "D"
    if mark >= 65:
        return "C"
    if mark >= 50:
        return "P"
    return "F"


def is_pass(mark):
    # A student passes with 50 or more
    return mark >= 50
