"""
Personal finance management tool that will give suggestions on smart financial decisions and calculate savings

By: Devon Vaz-Terry
"""

from final_project_dasilvad import valid_cash_amount


def calculate_total_assets(cash: float, other_assets: float) -> float:
    """
    Adds cash and savings to other assets to get the total value of everything
    the user owns.

    Parameters
    ----------
    cash : float
        The amount of money the user has in cash and savings, in dollars.
    other_assets : float
        Value of other assets such as a car, investments, or property, in
        dollars

    Returns
    -------
    float
        Total value of all the user's assets, in dollars
    """
    return cash + other_assets


def calculate_net_worth(assets: float, debts: float) -> float:
    """
    Subtracts the user's debts from their total assets to find their net worth.

    Parameters
    ----------
    assets : float
        Total value of the user's assets, in dollars
    debts : float
        Total amount owed on loans and credit cards, in dollars

    Returns
    -------
    float
        The user's net worth in dollars, negative if debts exceed assets
    """
    return assets - debts


def get_net_worth_message(net_worth: float) -> str:
    """
    Chooses an encouraging or warning message based on whether the user's net
    worth is positive, zero, or negative.

    Parameters
    ----------
    net_worth : float
        The user's net worth, in dollars

    Returns
    -------
    str
        Message describing the user's financial position
    """
    if net_worth > 0:
        return (
            "Great job! You own more than you owe. Consider putting extra "
            "money toward savings or investments to keep growing."
        )
    elif net_worth == 0:
        return (
            "You're breaking even. Paying down debt or building savings "
            "will move you into positive territory."
        )
    else:
        return (
            "Warning: your debts are greater than your assets. Focus on "
            "paying down high-interest debt first and avoid taking on more."
        )


def net_worth_calculator():
    """
    Main function for the feature. Asks for cash/savings, other assets, and
    debts, then prints the results.
    """
    print("\n--- Net Worth Calculator ---")
    cash = valid_cash_amount("Enter your cash and savings: $")
    other_assets = valid_cash_amount(
        "Enter the value of other assets (car, investments, property): $",
    )
    debts = valid_cash_amount("Enter your total debts (loans, credit cards): $")

    total_assets = calculate_total_assets(cash, other_assets)
    net_worth = calculate_net_worth(total_assets, debts)

    print(f"\nTotal assets: ${total_assets:,.2f}")
    print(f"Total debts:  ${debts:,.2f}")
    print(f"Net worth:    ${net_worth:,.2f}")
    print(get_net_worth_message(net_worth))


def get_positive_number(prompt: str, minimum: float = 0.0) -> float:
    """
    Asks the user for a number and keeps asking until they enter a valid number
    that is at least the minimum.

    Parameters
    ----------
    prompt : str
        Text shown to the user when asking for the number
    minimum : float, optional
        Smallest value the user is allowed to enter, default 0

    Returns
    -------
    float
        The valid number the user entered
    """
    while True:
        user_input = input(prompt).strip().replace(",", "").replace("$", "")
        try:
            number = float(user_input)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if number < minimum:
            print(f"Please enter a number that is at least {minimum}.")
        else:
            return number


def calculate_future_value(principal: float, rate: float, years: int) -> float:
    """
    Calculates what a starting amount of money will be worth after growing with
    compound interest for a number of years.

    Parameters
    ----------
    principal : float
        Amount of money the user starts with, in dollars
    rate : float
        Annual interest rate as a percentage, such as 5 for 5%
    years : int
        Number of years the money grows

    Returns
    -------
    float
        What the money will be worth after the given years, in dollars
    """
    return principal * (1 + rate / 100) ** years


def calculate_present_value(future_amount: float, rate: float, years: int) -> float:
    """
    Calculates how much money is needed today to reach a future goal after
    earning compound interest for a number of years.

    Parameters
    ----------
    future_amount : float
        Amount of money the user wants to have in the future, in dollars
    rate : float
        Annual interest rate as a percentage, such as 5 for 5%
    years : int
        Number of years until the money is needed

    Returns
    -------
    float
        Amount needed today to reach the goal, in dollars
    """
    return future_amount / (1 + rate / 100) ** years


def get_tvm_choice() -> int:
    """
    Asks the user to enter 1 for future value or 2 for present value, and asks
    again until the input is valid.

    Returns
    -------
    int
        The user's valid choice, 1 for future value or 2 for present value
    """
    while True:
        choice = input("Enter 1 for future value or 2 for present value: ").strip()
        if choice == "1":
            return 1
        elif choice == "2":
            return 2
        print("Invalid choice. Please enter 1 or 2.")


def time_value_calculator_():
    """
    Asks the user whether they want a future value or a present value, collects
    the amount, interest rate, and number of years, then prints the result.
    """
    print("\n--- Time Value of Money Calculator ---")
    choice = get_tvm_choice()

    if choice == 1:
        amount = get_positive_number("Enter the starting amount: $")
    else:
        amount = get_positive_number("Enter your future goal amount: $")

    rate = get_positive_number("Enter the annual interest rate (e.g. 5 for 5%): ")
    years = int(get_positive_number("Enter the number of years: ", 1))

    if choice == 1:
        result = calculate_future_value(amount, rate, years)
        print(f"\n${amount:,.2f} at {rate}% for {years} years will grow to ${result:,.2f}.")
    else:
        result = calculate_present_value(amount, rate, years)
        print(
            f"\nTo have ${amount:,.2f} in {years} years at {rate}%, you need ${result:,.2f} today.",
        )
