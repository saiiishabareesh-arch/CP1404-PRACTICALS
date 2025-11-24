"""
CP1404/CP5632 Practical
ProgrammingLanguage class.
"""


class ProgrammingLanguage:
    """Represent a programming language with typing, reflection and year."""

    def __init__(self, name, typing, reflection, year):
        """Initialise a ProgrammingLanguage instance."""
        self.name = name
        self.typing = typing              # "Static" or "Dynamic"
        self.reflection = reflection      # True/False
        self.year = year                  # int

    def __str__(self):
        """Return string representation of the programming language."""
        return (f"{self.name}, {self.typing} Typing, "
                f"Reflection={self.reflection}, "
                f"First appeared in {self.year}")

    def is_dynamic(self):
        """Return True if the language is dynamically typed."""
        return self.typing == "Dynamic"
