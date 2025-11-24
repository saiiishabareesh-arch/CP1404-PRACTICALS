"""
CP1404/CP5632 Practical
Client code for ProgrammingLanguage class.
"""

from programming_language import ProgrammingLanguage


def main():
    """Create ProgrammingLanguage objects and display dynamically typed ones."""
    python = ProgrammingLanguage("Python", "Dynamic", True, 1991)
    ruby = ProgrammingLanguage("Ruby", "Dynamic", True, 1995)
    visual_basic = ProgrammingLanguage("Visual Basic", "Static", False, 1991)

    # Print to test __str__ method
    print(python)

    # Store them in a list
    languages = [python, ruby, visual_basic]

    # Print dynamically typed languages
    print("The dynamically typed languages are:")
    for language in languages:
        if language.is_dynamic():
            print(language.name)


main()
