import re

from abc import ABC, abstractmethod


class Button(ABC):
    regex: re.Pattern[str]

    def __init__(self, match: re.Match[str]) -> None:
        self.match = match

    @classmethod
    def parse(cls, input: str) -> Button | None:
        match = cls.regex.fullmatch(input)
        if match:
            return cls(match)
        return None

    @abstractmethod
    def apply(self, screen: int) -> int:
        """Apply the button's transformation to the current screen."""
        pass


class Append(Button):
    regex = re.compile(r'\[(\d*)\]')

    def apply(self, screen: int) -> int:
        return screen * 10 + int(self.match.group(1))


class Multiply(Button):
    regex = re.compile(r'\[\*(\d*)\]')

    def apply(self, screen: int) -> int:
        return screen * int(self.match.group(1))


class Divide(Button):
    regex = re.compile(r'\[\/(\d*)\]')

    def apply(self, screen: int) -> int:
        return screen // int(self.match.group(1))


class Replace(Button):
    regex = re.compile(r'\[(\d*)->(\d*)\]')

    def apply(self, screen: int) -> int:
        digits = str(screen)
        return int(digits.replace(self.match.group(1), self.match.group(2)))


class Octal(Button):
    regex = re.compile(r'\[oct\]')

    def apply(self, screen: int) -> int:
        return int(f'{screen:o}')


class Backspace(Button):
    regex = re.compile(r'\[bksp\]')

    def apply(self, screen: int) -> int:
        if screen < 10:
            return 0
        digits = str(screen)
        return int(digits[:(len(digits)-1)])


BUTTONS = Button.__subclasses__()


def parse_button(input: str) -> Button:
    for cls in BUTTONS:
        button = cls.parse(input)
        if button is not None:
            return button
    raise ValueError(f'Failed to find a matching button for: {input}')
