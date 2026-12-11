"""Play a sound if the input is evenly divisible by certain numbers"""


def convert(number):
    """The function takes a int and divides it with a predefined set of numbers
    Parameters (int): any whole number
    returns(str): strings of output, or the input as string
    """
    if (
        number % 3 == 0 and number % 5 == 0 and number % 7 == 0
    ):  # checks everything in one go
        return "PlingPlangPlong"
    if number % 3 == 0 and number % 5 == 0:
        return "PlingPlang"
    if (
        number % 3 == 0 and number % 7 == 0
    ):  # checks based on a combination operation, great for small count of numbers like this
        return "PlingPlong"
    if number % 5 == 0 and number % 7 == 0:
        return "PlangPlong"
    if number % 3 == 0:
        return "Pling"
    if number % 5 == 0:  # individual
        return "Plang"
    if number % 7 == 0:
        return "Plong"
    return str(number)  # returns the original number as string


""" Mistakes """
# I used number %3 as a condition and it returned error. did a little research and found that it returns falsy value. so explicitly mentioned it as 0 to make it truthy.
