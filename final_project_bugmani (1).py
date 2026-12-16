"""
Personal finance management tool that will give suggestions on smart financial decisions and calculate savings

By: Isaac Bugman
"""

from final_project_dasilvad import valid_cash_amount

def calculate_cashflow(income: float, expenses: float) -> float:
    """
    Finds how much money is left over after planned weekly expenses

    Parameters
    ----------
    income : float
        The total amount of money the user earned during the week.
    expenses : float
        The amount of money expected to be spent during the week

    Returns
    -------
    float
        The amount of money remaining after subtracting weekly expenses from
        weekly income.
    """
    # TODO: implement this function
    return 0.0


def calculate_savings_plan(cashflow: float, goal: float) -> tuple[float, int]:
    """
    Calculates 50% of leftover weekly cashflow as the suggested weekly savings
    amount and returns it along with the number of weeks needed to reach their
    goal

    Parameters
    ----------
    cashflow : float
        The amount of money remaining after weekly expenses
    goal : float
        The total amount of money the user wants to save up.

    Returns
    -------
    float
        The recommended weekly savings amount, calculated as 50 percent of
        leftover cashflow.
    int
        The number of weeks to each the savings goal
    """
    # TODO: implement this function
    return 0.0, 0


def get_savings_tip(cashflow: float, goal: float) -> str:
    """
    Provides a savings tip based on the user's weekly cash flow.

    Parameters
    ----------
    cashflow : float
        The amount of money remaining after subtracting weekly expenses from
        income.
    goal : float
        The total amount the user wants to save, or zero if no goal was entered.

    Returns
    -------
    str
        A savings recommendation based on whether the user's weekly cashflow is
        positive, negative, or zero.
    """
    # TODO: implement this function
    # Calls calculate_savings_plan()
    return ""


def weekly_savings_suggestion():
    """
    Prompts the user for weekly income and planned spending, checks leftover
    cashflow, warns if overspending, or asks for a savings goal and displays a
    weekly savings plan.
    """
    # TODO: implement this function
    # Calls calculate_cashflow(), get_savings_tip(), valid_cash_amount()
    # Has direct user output
    pass


