"""
Tests for the Personal Finance Helper main program.

Run with:  python -m unittest test_final_project.py -v
       or: pytest test_final_project.py -v

Change MODULE_NAME below to the file name (without .py) of your main program.
The three teammate modules are replaced with stubs, so these tests only check
the main program's own logic (input validation, menu, and routing).
"""

import importlib
import io
import sys
import unittest
from types import ModuleType
from unittest.mock import MagicMock, patch

MODULE_NAME = "final_project"  # <-- the name of the file that holds menu() / main()


def load_main_module():
    """Import the main program with the teammates' modules stubbed out."""
    stubs = {
        "final_project_bugmani": ["weekly_savings_suggestion"],
        "final_project_dasilvad": ["splurge_suggestions"],
        "final_project_vaz_terryd": ["net_worth_calculator", "time_value_calculator_"],
    }
    for stub_name, functions in stubs.items():
        stub = ModuleType(stub_name)
        for func in functions:
            setattr(stub, func, MagicMock(name=func))
        sys.modules[stub_name] = stub

    sys.modules.pop(MODULE_NAME, None)
    return importlib.import_module(MODULE_NAME)


app = load_main_module()


class TestCheckValidNum(unittest.TestCase):
    def test_valid_numbers(self):
        for text in ["1", "2", "3", "4", "5"]:
            with self.subTest(text=text):
                self.assertTrue(app.check_valid_num(text, 1, 5))

    def test_boundaries_are_inclusive(self):
        self.assertTrue(app.check_valid_num("1", 1, 5))
        self.assertTrue(app.check_valid_num("5", 1, 5))

    def test_out_of_range(self):
        self.assertFalse(app.check_valid_num("0", 1, 5))
        self.assertFalse(app.check_valid_num("6", 1, 5))
        self.assertFalse(app.check_valid_num("-3", 1, 5))

    def test_non_numeric_input(self):
        for text in ["", "   ", "abc", "1a", "two", "!"]:
            with self.subTest(text=text):
                self.assertFalse(app.check_valid_num(text, 1, 5))

    def test_decimal_input_is_rejected(self):
        self.assertFalse(app.check_valid_num("2.5", 1, 5))
        self.assertFalse(app.check_valid_num("3.0", 1, 5))

    def test_surrounding_whitespace_is_allowed(self):
        self.assertTrue(app.check_valid_num("  3  ", 1, 5))


class TestMenu(unittest.TestCase):
    def setUp(self):
        # Fresh mocks for each test so call counts never leak between tests
        patchers = {
            "net_worth": patch.object(app, "net_worth_calculator"),
            "time_value": patch.object(app, "time_value_calculator_"),
        }
        self.mocks = {}
        for key, patcher in patchers.items():
            self.mocks[key] = patcher.start()
            self.addCleanup(patcher.stop)

    def run_menu(self, inputs):
        with patch("builtins.input", side_effect=inputs), \
                patch("sys.stdout", new_callable=io.StringIO) as out:
            result = app.menu()
        return result, out.getvalue()

    def test_choice_1_runs_net_worth_calculator(self):
        result, _ = self.run_menu(["1"])
        self.assertEqual(result, 1)
        self.mocks["net_worth"].assert_called_once()
        self.mocks["time_value"].assert_not_called()

    def test_choice_2_runs_time_value_calculator(self):
        result, _ = self.run_menu(["2"])
        self.assertEqual(result, 2)
        self.mocks["time_value"].assert_called_once()
        self.mocks["net_worth"].assert_not_called()

    def test_choices_3_4_5_are_returned_without_running_calculators(self):
        for choice in (3, 4, 5):
            with self.subTest(choice=choice):
                result, _ = self.run_menu([str(choice)])
                self.assertEqual(result, choice)
        self.mocks["net_worth"].assert_not_called()
        self.mocks["time_value"].assert_not_called()

    def test_invalid_input_reprompts_until_valid(self):
        result, output = self.run_menu(["abc", "9", "", "5"])
        self.assertEqual(result, 5)
        self.assertEqual(output.count("Invalid choice"), 3)

    def test_menu_displays_all_options(self):
        _, output = self.run_menu(["5"])
        for text in ["Net worth calculator", "Time value of money calculator",
                     "Splurge suggestions", "Weekly savings suggestion", "Quit"]:
            self.assertIn(text, output)


class TestMain(unittest.TestCase):
    def setUp(self):
        names = ["net_worth_calculator", "time_value_calculator_",
                 "splurge_suggestions", "weekly_savings_suggestion"]
        self.mocks = {}
        for name in names:
            patcher = patch.object(app, name)
            self.mocks[name] = patcher.start()
            self.addCleanup(patcher.stop)

    def run_main(self, inputs):
        with patch("builtins.input", side_effect=inputs), \
                patch("sys.stdout", new_callable=io.StringIO) as out:
            app.main()
        return out.getvalue()

    def test_quit_immediately_says_goodbye(self):
        output = self.run_main(["5"])
        self.assertIn("Goodbye", output)
        for mock in self.mocks.values():
            mock.assert_not_called()

    def test_splurge_option_calls_splurge_suggestions(self):
        self.run_main(["3", "5"])
        self.mocks["splurge_suggestions"].assert_called_once()
        self.mocks["weekly_savings_suggestion"].assert_not_called()

    def test_weekly_savings_option_calls_weekly_savings_suggestion(self):
        self.run_main(["4", "5"])
        self.mocks["weekly_savings_suggestion"].assert_called_once()
        self.mocks["splurge_suggestions"].assert_not_called()

    def test_net_worth_and_time_value_run_from_menu(self):
        self.run_main(["1", "2", "5"])
        self.mocks["net_worth_calculator"].assert_called_once()
        self.mocks["time_value_calculator_"].assert_called_once()

    def test_multiple_rounds_before_quitting(self):
        output = self.run_main(["3", "4", "3", "1", "5"])
        self.assertEqual(self.mocks["splurge_suggestions"].call_count, 2)
        self.assertEqual(self.mocks["weekly_savings_suggestion"].call_count, 1)
        self.assertEqual(self.mocks["net_worth_calculator"].call_count, 1)
        self.assertIn("Goodbye", output)

    def test_invalid_input_does_not_trigger_any_feature(self):
        self.run_main(["x", "0", "7", "5"])
        for mock in self.mocks.values():
            mock.assert_not_called()


if __name__ == "__main__":
    unittest.main()])
