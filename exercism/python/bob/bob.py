"""Function to check how lackadaisical Bob replies"""


def response(hey_bob):
    """Checks the replies based on a given input or tone
    Parameters (str): the question
    Return (str): lackadaisical answers of Bob
    """
    bob = hey_bob.strip().split(
        ","
    )  # the input is stripped, split and fed into list with commas
    if any("?" in x for x in bob):  # checks if ? is present in the list
        if bob[-1].endswith("?"):  # checks if last character endswith ?
            if any(
                x.istitle() or x.islower() for x in bob
            ):  # used google to get this code, but I gave my own logic. checks if any character is on titlecase or lowercase. Any helps to check even if there is non aplhanum items
                return "Sure."
            if any(x.isupper() for x in bob):  # checks if the input is all caps with ?
                return "Calm down, I know what I'm doing!"
            return "Sure."  # anything not, but ends with ?
    if any(x.isupper() for x in bob):  # all caps, but no ?
        return "Whoa, chill out!"
    if any(x.isspace() for x in bob or "" in bob):  # if there is nothing or whitespace
        return "Fine. Be that way!"
    if "" in bob:
        return "Fine. Be that way!"
    return "Whatever."  # anything other than the above condition


""" Mistakes """

# def response(hey_bob):

# if hey_bob[-1] == "?" and (hey_bob[1:-1].islower() and hey_bob[1].isupper()):
#     return "Sure."
# if hey_bob[1:-1].isupper() and hey_bob[-1] != "?":
#     return "Whoa, chill out!"
# if hey_bob[-1] == "?" and hey_bob[1:-1].isupper():
#     return "Calm down, I know what I'm doing!"
# if hey_bob.isspace():
#         return "Fine. Be that way!"
#     return "Whatever."
