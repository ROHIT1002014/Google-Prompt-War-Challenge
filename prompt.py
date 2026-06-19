"""
Module for generating epic cinematic scene prompts.
"""

from typing import final


@final
class PromptGenerator:
    """Generates visual prompts for AI image synthesis."""

    def __init__(self) -> None:
        self._base_prompt: str = (
            "Epic cinematic scene combining a world-famous white marble monument at dawn, "
            "sacred riverside ghats glowing with countless lamps during an evening ceremony, "
            "devotees gathering for the largest spiritual congregation on Earth, "
            "intricate Nawabi architecture, classical dance and music performances, "
            "vibrant markets selling traditional sweets and crafts, fertile agricultural landscapes, "
            "migrating Siberian birds over wetlands, ultra-realistic, award-winning photography, "
            "dramatic lighting, atmospheric depth, breathtaking composition, 8K, "
            "no text, no words, no maps, no logos."
        )

    def get_prompt(self) -> str:
        """
        Retrieves the base cinematic prompt.

        Returns:
            str: The cinematic scene prompt.
        """
        return self._base_prompt


def main() -> None:
    """Main execution point."""
    generator = PromptGenerator()
    print(generator.get_prompt())


if __name__ == "__main__":
    main()
