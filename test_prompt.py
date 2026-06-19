import unittest
from prompt import PromptGenerator


class TestPromptGenerator(unittest.TestCase):
    """Unit tests for the PromptGenerator class."""

    def setUp(self) -> None:
        """Initialize the PromptGenerator before each test."""
        self.generator = PromptGenerator()

    def test_get_prompt_returns_string(self) -> None:
        """Ensure get_prompt returns a string object."""
        result = self.generator.get_prompt()
        self.assertIsInstance(result, str)

    def test_get_prompt_content(self) -> None:
        """Check for key elements in the generated prompt."""
        result = self.generator.get_prompt()
        self.assertIn("Epic cinematic scene", result)
        self.assertIn("white marble monument", result)
        self.assertIn("8K", result)

    def test_prompt_no_text_keywords(self) -> None:
        """Ensure the prompt contains negative constraints (e.g., no text)."""
        result = self.generator.get_prompt()
        self.assertIn("no text", result)
        self.assertIn("no words", result)
        self.assertIn("no logos", result)

    def test_prompt_length(self) -> None:
        """Check that the prompt string is sufficiently long."""
        result = self.generator.get_prompt()
        self.assertGreater(len(result), 100)


if __name__ == '__main__':
    unittest.main()
