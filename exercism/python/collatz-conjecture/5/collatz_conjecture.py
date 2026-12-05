"""
checking Collatz Conjecture
"""
def steps(number):
    """
    This function takes one input, and returns the number of takes it took to fulfil the Collatz Conjecture.

    parametrs: 
        number: can be anything, but only accepted if it is int and greater than 0
    return (int) : returns the number of steps it took to reach 1. 

    Here, I used two if conditions to check if the number is positive integer, and if number is equal to 1. The number is then saved to a list, if positive, and then     the maths operation is done. Each iteration is saved to the list and then once it reaches 1, we take the count of list, and substract one from it ( started the       list from the original number). 

    The other way is to just use a incrementing variable, it saves memory and faster. It is for second iteration
    """
    if not isinstance(number,int) or number <= 0:
        raise ValueError("Only positive integers are allowed")
    if number == 1: 
        return 0
        
    count = []
    count.append(number)
    number_to_check = count[-1]
    while number_to_check != 1:
        if number_to_check % 2 == 0:
            number_to_check = int(number_to_check / 2)
        else: number_to_check = (number_to_check * 3) + 1
        count.append(number_to_check)
    value = (len(count)) - 1
    return value
        

"""
While the final code and output came out exactly right, and there was some suggestions to improve it, the initial ones were full of bugs and out of logic. My learning jouney won't be complete without it and the mistakes and iteration are updated down below.
First:
def steps(number):
    if type(number) != int and number <= 0:
        raise ValueError("Only positive integers are allowed")
    else: return number

def maths(number):
    
    number_to_check = steps(number)
    if number_to_check == 1:
        return "Zero steps for one"
    else:
        while number_to_check != 1:
            count = []
            if number_to_check % 2 == 0:
                number_to_check = number_to_check / 2
            else: number_to_check = (number_to_check * 3) + 1
            number_to_check = count.append
        value = len(count)
        return value


1. The mistake with this iteration was I created an another function, and the test case was calling a differetn one. Also, using and operator was wrong, it should have been or. 
2. declared the list inside while loop. append fucncion had no paranthesis. 

Second:

def steps(number):
    if type(number) != int or number <= 0:
        raise ValueError("Only positive integers are allowed")
    else: return number

def maths(number):
   
    number_to_check = steps(number)
    if number_to_check == 1:
        return 0
    else:
        count = []
        while number_to_check != 1:
            if number_to_check % 2 == 0:
                number_to_check = number_to_check / 2
                number_to_check = count.append()
            else: number_to_check = (number_to_check * 3) + 1
            number_to_check = count.append()
        value = len(count)
        return value
1. the and was changed to or, list moved outside put append in more places. it gave me wrong output. 

Third: 

def steps(number):
    if type(number) != int or number <= 0:
        raise ValueError("Only positive integers are allowed")
    else: return number

def maths(number):
  
    number_to_check = steps(number)
    if number_to_check == 1:
        return 0
    else:
        count = []
        while number_to_check != 1:
            if number_to_check % 2 == 0:
                number_to_check = number_to_check / 2
                count.append(number_to_check)
            else: number_to_check = (number_to_check * 3) + 1
            count.append(number_to_check)
        value = len(count)
        return value
Updated append but still it was not getting right.

Fourth: 

def steps(number):
    if type(number) != int or number <= 0:
        raise ValueError("Only positive integers are allowed")
    elif number == 1:
        return 0
    else: return number

def maths(number):
  
    number_to_check = steps(number)
    count = []
    while steps(number) != 1:
        if steps(number) % 2 == 0:
            number_to_check = int(steps(number) / 2)
        else: number_to_check = (steps(number) * 3) + 1
        count.append(number_to_check)
        value = len(count)
    return value

Realised the function call and moved it inside steps. Number of errors got reduced. 

Fifth: 

def steps(number):
    if type(number) != int or number <= 0:
        raise ValueError("Only positive integers are allowed")
    elif number == 1:
        return 0
    else: return number

def maths(number):
  
    count = count.append(steps(number))
    number_to_check = count[-1]
    while number_to_check != 1:
        if number_to_check % 2 == 0:
            number_to_check = int(number_to_check / 2)
        else: number_to_check = (number_to_check * 3) + 1
        count.append(number_to_check)
        value = len(count)
    return value

found that count = count.append(steps(number)) this returns none, and another eye opener. 

Sixth:

def steps(number):
    if type(number) != int or number <= 0:
        raise ValueError("Only positive integers are allowed")
    elif number == 1:
        return 0
    else: return number

def maths(number):
  
    count = []
    count.append(steps(number))
    number_to_check = count[-1]
    while number_to_check != 1:
        if number_to_check % 2 == 0:
            number_to_check = int(number_to_check / 2)
        else: number_to_check = (number_to_check * 3) + 1
        count.append(number_to_check)
        value = len(count)
    return value

At this point I was close to the answer, removed maths fucntion and made it a single one. It worked. Then came the better suggestion to make the code more readable and efficient. 
"""


#It took me more than 2 hours to find a solution to this
#At some point I used AI, but not to get any codes. AI acted as my tutor, walked me through the mistakes I made, and made me go to documentation on the mistaked I made. This was quite good ( No point in making AI do all the work if I cannot use it effectively).
#I am sure the two hours for this code is beyond the bar, but it was two hours well spend. Learnt and relearnt a lot of new ideas and concepts.
#My logical reasoning needs to improve,and I need to work on that.