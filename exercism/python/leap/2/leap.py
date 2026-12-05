""" Function to check leap year"""
def leap_year(year):
    """ 
    This function checks whether the input year is leap year or not.
    Parameters:
        year(int): any year
    Return:
        bool: True or False

    The function checks whether the year is leap or not in a 3 step way. The code can be reduced further, but I got it right in this logic, and did not want to just blindly copy something from google.
    First it looks if the last two digits are zero. Tells year is possibly a century year. Then if it is both divisible by 100 and 400, then leap.
    if last two are not zero, then evenly divisible by 4 it should be. 
    """
    if str(year)[-2:] == '00':
        if year % 100 == 0:
            return year % 400 == 0 
    return year % 4 == 0
   
"""Mistakes:"""
# 1. 
#     def leap_year(year):
#         return True if year % 4 == 0 and (year % 100 and year % 400) == 0 else False
# 2. 
#     def leap_year(year):
#         return True if year % 4 == 0 or (year % 100 and year % 400) == 0 else False
# 3.
# def leap_year(year):
#     if year % 100 == 00:
#         return True if (year % 100 and year % 400) == 0 else False
#     return True if year % 4 == 0 else False
# 4. 

#     if str(year[:-2]) == 00: returned an error TypeError: 'int' object is not subscriptable. Correct is str(year)[:-2]
# another correction, I put str(year)[:-2] and equated to 00. But since it returns a string, condition failed. Also, the output was '21' and not '00'. The correct form is str(year)[-2:]