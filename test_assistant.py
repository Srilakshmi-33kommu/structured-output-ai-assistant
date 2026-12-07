import unittest
from main import route_message
from validator import validate_output, OutputValidationError

class AssistantTests(unittest.TestCase):
    def test_lab_category(self):
        self.assertEqual(route_message("The microscope in lab is broken")["category"], "laboratory")
    def test_empty_input(self):
        with self.assertRaises(ValueError):
            route_message(" ")
    def test_bad_json(self):
        with self.assertRaises(OutputValidationError):
            validate_output("{bad json")
    def test_invalid_category(self):
        with self.assertRaises(OutputValidationError):
            validate_output('{"category":"sports","response":"Hi","confidence":0.5}')

if __name__ == "__main__":
    unittest.main()
