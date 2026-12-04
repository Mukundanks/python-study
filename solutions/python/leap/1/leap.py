def leap_year(year):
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