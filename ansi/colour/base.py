# pylint: disable=C0103,R0903
from typing import TypeVar, Union, cast

from ansi.sequence import sequence

__all__ = ['Graphic']

T = TypeVar('T', str, 'Graphic')


class Graphic(object):
    """
    Compose a Select Graphic Rendition (SGR) ANSI escape sequence.
    """

    def __init__(self, *values: Union[str, 'Graphic']) ->None:
        """Create a new graphics object with a list of commands."""
        self._values = []
        for value in values:
            if isinstance(value, Graphic):
                self._values.extend(value._values)
            else:
                self._values.append(str(value))

    def __add__(self, other: T) ->T:
        """Append either a string to the escape sequence resulting in a new string, or combine with more commands."""
        if isinstance(other, str):
            return cast(T, self.sequence + other)
        elif isinstance(other, Graphic):
            return cast(T, Graphic(*(self._values + other._values)))
        else:
            return NotImplemented

    def __radd__(self, other: T) ->T:
        """Append either a string to the escape sequence resulting in a new string, or combine with more commands."""
        if isinstance(other, str):
            return cast(T, other + self.sequence)
        elif isinstance(other, Graphic):
            return cast(T, Graphic(*(other._values + self._values)))
        else:
            return NotImplemented

    def __call__(self, text: str, reset: bool=True) ->str:
        """Apply the escape sequence to a string, issuing a reset at the end if desired."""
        result = self.sequence + text
        if reset:
            result += sequence('0')
        return result

    @property
    def sequence(self) ->str:
        """Returns the formatted escape sequence with all values passed to this object."""
        return sequence(*self._values)

    def __str__(self) ->str:
        return self.sequence
