"""
Personal finance management tool that will give suggestions on smart financial decisions and calculate savings

By: Devyn DaSilva
"""

def saved_amount():
    """
    Places user amounts into a file
    """
    # TODO: implement this function
    pass


def read_saved_amount():
    """
    Reads back saved amount from previous entries
    """
    # TODO: implement this function
    pass


def valid_cash_amount(cash_amount: float) -> float:
    """
    Prompts the user for a dollar amount and validates the input.
    Repeatedly asks for input until a valid amount is entered.
    Makes sure input is not a string or has more than 2 numbers past the decimal
    point

    Parameters
    ----------
    cash_amount : float
        the cash amount that the user input, validated

    Returns
    -------
    float
        cash amount from user input
    """
    # TODO: implement this function
    return 0.0


def get_saved_amount(cash_amount: float) -> float:
    """
    Asks the user for the saved amount of that week

    Parameters
    ----------
    cash_amount : float
        user input the amount of cash they have saved

    Returns
    -------
    float
        the amount of cash from the user
    """
    # TODO: implement this function
    # Calls valid_cash_amount()
    # Has direct user input that requires validation
    return 0.0


def generate_splurge_suggestion(current_cash_amount: float, previous_cash_amount: float) -> str:
    """
    Generates a suggestion for spending based on user input

    Parameters
    ----------
    current_cash_amount : float
        the amount that the user has saved up
    previous_cash_amount : float
        amount of cash user input most recently

    Returns
    -------
    str
        the suggestion from a file that correlates with the amount of money
        saved
    """
    # TODO: implement this function
    return ""


def display_suggestion():
    """
    Displays generated suggestion to user
    """
    # TODO: implement this function
    # Has direct user output
    pass


def splurge_suggestions():
    """
    Option from menu that asks user for savings this week and gives a suggestion
    based on how much they have saved
    """
    # TODO: implement this function
    # Calls saved_amount(), read_saved_amount(), get_saved_amount(), generate_splurge_suggestion(), display_suggestion()
    pass


