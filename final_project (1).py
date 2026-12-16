"""
Personal finance management tool that will give suggestions on smart financial decisions and calculate savings

By: Isaac Bugman, Devon Vaz-Terry, and Devyn DaSilva
"""

from final_project_bugmani import weekly_savings_suggestion
from final_project_dasilvad import splurge_suggestions
from final_project_vaz_terryd import net_worth_calculator, time_value_calculator_

QUIT_CHOICE = 5


def check_valid_num(user_input: str, low: int, high: int) -> bool:
    """
    Checks if the number that the user input is valid

    Parameters
    ----------
    user_input : str
        The text the user typed
    low : int
        Smallest allowed whole number
    high : int
        Largest allowed whole number

    Returns
    -------
    bool
        True if the input is a whole number between low and high (inclusive)
    """
    try:
        number = int(user_input.strip())
    except ValueError:
        return False
    return low <= number <= high


def menu() -> int:
    """
    The initial menu the user sees when first starting the program.
    Runs the net worth and time value calculators directly, and returns the
    user's choice so main() can handle the rest.

    Returns
    -------
    int
        The valid menu choice the user entered
    """
    while True:
        print("\n=== Personal Finance Helper ===")
        print("1. Net worth calculator")
        print("2. Time value of money calculator")
        print("3. Splurge suggestions")
        print("4. Weekly savings suggestion")
        print(f"{QUIT_CHOICE}. Quit")

        user_input = input("Choose an option (1-5): ")
        if not check_valid_num(user_input, 1, QUIT_CHOICE):
            print("Invalid choice. Please enter a number from 1 to 5.")
            continue

        choice = int(user_input)
        if choice == 1:
            net_worth_calculator()
        elif choice == 2:
            time_value_calculator_()
        return choice


def main():
    choice = menu()
    while choice != QUIT_CHOICE:
        if choice == 3:
            splurge_suggestions()
        elif choice == 4:
            weekly_savings_suggestion()
        choice = menu()
    print("Thanks for using the Personal Finance Helper. Goodbye!")


if __name__ == "__main__":
    main()
