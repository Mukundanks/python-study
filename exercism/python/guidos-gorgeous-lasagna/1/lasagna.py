"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""



EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 15

#TODO (student): Remove 'pass' and complete the 'bake_time_remaining()' function below.
def bake_time_remaining(oven_time):
    """Calculate the bake time remaining.

    Parameters:
        elapsed_bake_time (int): The baking time already elapsed.

    Returns:
        int: The remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    """
    elapsed_bake_time = EXPECTED_BAKE_TIME - oven_time
    return elapsed_bake_time
    


#TODO (student): Define the 'preparation_time_in_minutes()' function below.
def preparation_time_in_minutes(number_of_layers):
# To avoid the use of magic numbers (see: https://en.wikipedia.org/wiki/Magic_number_(programming)), you should define a PREPARATION_TIME constant.
# You can do that on the line below the 'EXPECTED_BAKE_TIME' constant.
# This will make it easier to do calculations, and make changes to your code.
    """ calculate prep time for lasagna in minutes
    parameters:
            number of layers(int) : the number of items we do before taking it to oven
    returns:
            int: total time for prep
            this function takes one input as total number of layers and multiply it with int 2, assuming each layer takes 2 minutes. 
    """
    return number_of_layers * 2
    


#TODO (student): define the 'elapsed_time_in_minutes()' function below.

def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """ calculate the total time spent in kitchen
    parameters:
            number of layers(int): number of items we do before taking it to oven, called from fucntion preparation_time_in_minutes
            elapsed bake time(int): the total time spent in oven as of now. 
    returns:
            int: total time spent based on prep time and time in oven, in minutes
            this function takes two inputs, add them, and return an int value
    """
    time = preparation_time_in_minutes(number_of_layers) + elapsed_bake_time
    return time

# TODO (student): Remember to go back and add docstrings to all your functions
#  (you can copy and then alter the one from bake_time_remaining.)
