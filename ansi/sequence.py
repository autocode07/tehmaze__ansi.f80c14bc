import sys

from typing import Any, List, Optional, TYPE_CHECKING, Union

if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

if TYPE_CHECKING:
    from ansi.colour.base import Graphic

CSI = '\x1b['
OSC = '\x1b]'
BEL = '\a'


class SequenceGenerator(Protocol):
    def __call__(self, *vals: Union[int, str, "Graphic"]) -> str: ...


def sequence(letter: str, fields: int = 1,
             default: Optional[List[Union[int, str, "Graphic"]]] = None) -> SequenceGenerator:
    """Create a function that creates escape sequences."""

    def _sequence(*values: Union[int, str, 'Graphic']) ->str:
        """TODO: Implement this function"""
        # Convert all values to strings
        str_values = [str(v) for v in values]
    
        # If we have fewer values than expected fields, pad with defaults
        if len(str_values) < fields:
            if default:
                # Use default values to fill missing fields
                for i in range(len(str_values), fields):
                    if i < len(default):
                        str_values.append(str(default[i]))
                    else:
                        str_values.append('')
            else:
                # Pad with empty strings if no default provided
                str_values.extend([''] * (fields - len(str_values)))
    
        # Join values with semicolons and create the escape sequence
        params = ';'.join(str_values)
        return CSI + params + letter

    return _sequence


class OSCGenerator(Protocol):
    def __call__(*args: str, **kwargs: Any) -> str: ...


def osc(number: Union[int, str]) -> OSCGenerator:
    """Create a function that creates OSC sequences."""

    def _osc(*args: str, **kwargs: Any) -> str:
        key_value_pairs = ["%s=%s" % (k, v) for (k, v) in kwargs.items()]
        return ''.join([
            OSC,
            str(number),
            ';',
            ';'.join(list(args) + key_value_pairs),
            BEL,
        ])

    return _osc
