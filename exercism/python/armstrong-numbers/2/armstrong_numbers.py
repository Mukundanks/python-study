def is_armstrong_number(number):
    if number > 0 or isinstance(number, int):
        number_obtained = [int(value) for value in str(number)]
        sum_obtained = 0
        for item in number_obtained:
            sum_obtained += pow(item, len(number_obtained))
        if sum_obtained == number:
            return True
        return False
            
    raise ValueError("Number should be whole number")

    
   
"""Mistakes:"""
# def is_armstrong_number(number):
#     if number > 0 or isinstance(number, int):
#         number_obtained = [int(i) for i in number]
#         sum = 0
#         for item in number_obtained:
#             sum += pow(item, len(number_obtained))
#         if sum == number:
#             return "Armstrong Number"
#         return "Not an Armstrong Number"
            
#     raise ValueError("Number should be whole number")


# Threw an error TypeError: 'int' object is not iterable. This was because cannot directly loop over a number or result of len()

# changed this: number_obtained = [int(i) for i in number] to range(number). This got into an infinite loop, and the editor showed an error.
# Googled and found the next best way is to use str(), and it worked out. 

# The next error was with return value. I set it as Armstrong number and not an armstrong number, but the test expected True or False. Updated and code ran successfully.

  
