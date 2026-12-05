"""Determine if a triangle is equilateral, isosceles, or scalene."""


def equilateral(sides):
    """Check if a triangle is equilateral.
    Parameters:
            sides(list): A list of three numbers representing the lengths of the sides of a triangle.
            Returns:
                    bool: True if the triangle is equilateral, False otherwise."""
    if triangle(sides):
        return sides[0] == sides[1] == sides[2]
    return False


def isosceles(sides):
    """Check if a triangle is isosceles.
    Parameters:
            sides(list): A list of three numbers representing the lengths of the sides of a triangle.
            Returns:
                    bool: True if the triangle is isosceles, False otherwise."""
    if triangle(sides):
        return sides[0] == sides[1] or sides[1] == sides[2] or sides[0] == sides[2]
    return False


def scalene(sides):
    """Check if a triangle is scalene.
    Parameters:
            sides(list): A list of three numbers representing the lengths of the sides of a triangle.
            Returns:
                    bool: True if the triangle is scalene, False otherwise."""
    if triangle(sides):
        return sides[0] != sides[1] and sides[1] != sides[2] and sides[0] != sides[2]
    return False


def degenerate(sides):
    """Check if a triangle is degenerate.
    Parameters:
            sides(list): A list of three numbers representing the lengths of the sides of a triangle.
            Returns:
                    bool: True if the triangle is degenerate, False otherwise."""

    if triangle(sides):
        return (
            sides[0] + sides[1] == sides[2]
            or sides[1] + sides[2] == sides[0]
            or sides[0] + sides[2] == sides[1]
        )
    return False


def triangle(sides):
    """This function checks of the input values satisfy the below conditions.

    Parameters:
        sides(list): A list of three numbers representing the lengths of the sides of a triangle.
    Returns:
        bool: True if the sides satisfies given conditions to become a triangle
    """

    if (
        sides[0] > 0 and sides[1] > 0 and sides[2] > 0
    ):  # sides must me greater than zero
        if (
            sides[0] + sides[1] > sides[2]
            and sides[1] + sides[2] > sides[0]
            and sides[0] + sides[2] > sides[1]
        ):  # sum of two sides must be greater than third side
            return True
    return False


""" Mistakes"""

# Declared a list called sides at first, then tried to call from it without adding anything to it. The list was not needed, so I removed it.
# Just used a boolean expression at first to see if the sides fulfil the triangle conditions at first, then realised need to check >0 and the triangle inequality. Added those checks.

# updates:
# Felt like the code is very repetitive in each function. Trying to see if I can overcome that.

# def equilateral(sides):
#     """Check if a triangle is equilateral.
#     Parameters:
#             sides(list): A list of three numbers representing the lengths of the sides of a triangle.
#             Returns:
#                     bool: True if the triangle is equilateral, False otherwise."""
#     if sides[0] > 0 and sides[1] > 0 and sides[2] > 0:
#         if (
#             sides[0] + sides[1] > sides[2]
#             and sides[1] + sides[2] > sides[0]
#             and sides[0] + sides[2] > sides[1]
#         ):
#             return sides[0] == sides[1] == sides[2]
#     return False


# def isosceles(sides):
#     """Check if a triangle is isosceles.
#     Parameters:
#             sides(list): A list of three numbers representing the lengths of the sides of a triangle.
#             Returns:
#                     bool: True if the triangle is isosceles, False otherwise."""
#     if sides[0] > 0 and sides[1] > 0 and sides[2] > 0:
#         if (
#             sides[0] + sides[1] > sides[2]
#             and sides[1] + sides[2] > sides[0]
#             and sides[0] + sides[2] > sides[1]
#         ):
#             return sides[0] == sides[1] or sides[1] == sides[2] or sides[0] == sides[2]
#     return False


# def scalene(sides):
#     """Check if a triangle is scalene.
#     Parameters:
#             sides(list): A list of three numbers representing the lengths of the sides of a triangle.
#             Returns:
#                     bool: True if the triangle is scalene, False otherwise."""
#     if sides[0] > 0 and sides[1] > 0 and sides[2] > 0:
#         if (
#             sides[0] + sides[1] > sides[2]
#             and sides[1] + sides[2] > sides[0]
#             and sides[0] + sides[2] > sides[1]
#         ):
#             return (
#                 sides[0] != sides[1] and sides[1] != sides[2] and sides[0] != sides[2]
#             )
#     return False

# def degenerate(sides):
#     """Check if a triangle is degenerate.
#     Parameters:
#             sides(list): A list of three numbers representing the lengths of the sides of a triangle.
#             Returns:
#                     bool: True if the triangle is degenerate, False otherwise."""

#     if sides[0] > 0 and sides[1] > 0 and sides[2] > 0:
#         if (
#             sides[0] + sides[1] > sides[2]
#             and sides[1] + sides[2] > sides[0]
#             and sides[0] + sides[2] > sides[1]
#         ):
#             return sides[0] + sides[1] == sides[2] or sides[1] + sides[2] == sides[0] or sides[0] + sides[2] == sides[1]
#     return False
