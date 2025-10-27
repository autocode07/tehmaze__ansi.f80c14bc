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


def sequence(letter: str, fields: int=1, default: Optional[List[Union[int,
    str, 'Graphic']]]=None) ->SequenceGenerator:
    """Create a function that creates escape sequences."""
    
    def _sequence(*vals: Union[int, str, "Graphic"]) -> str:
        # Convert all values to strings, handling Graphic objects if they have a string representation
        str_vals = []
        for val in vals:
            if hasattr(val, '__str__'):
                str_vals.append(str(val))
            else:
                str_vals.append(str(val))
        
        # If we have fewer values than expected fields, pad with defaults
        if len(str_vals) < fields and default:
            # Add default values for missing fields
            for i in range(len(str_vals), min(fields, len(str_vals) + len(default))):
                if i - len(str_vals) < len(default):
                    default_val = default[i - len(str_vals)]
                    str_vals.append(str(default_val))
        
        # Join parameters with semicolons and create the escape sequence
        if str_vals:
            params = ';'.join(str_vals)
            return CSI + params + letter
        else:
            return CSI + letter
    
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
