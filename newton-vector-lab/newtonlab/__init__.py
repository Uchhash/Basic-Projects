"""newtonlab: vectors and Newton's laws for students, with the working shown.

Quick start::

    >>> from newtonlab import atwood
    >>> print(atwood(5, 3))          # full working
    >>> atwood(5, 3).a                # just the number
"""
from .solution import Solution
from .vectors import Vector, resultant, resolve, add_forces, work_done, torque, parallelogram_area
from .dynamics import (block_on_incline, angle_of_repose, atwood, table_and_hanging,
                       incline_and_hanging, two_blocks_opposing_forces, lift, kinematics)
from .statics import two_strings, lami

__version__ = "1.0.0"
__all__ = [
    "Solution", "Vector", "resultant", "resolve", "add_forces", "work_done", "torque", "parallelogram_area",
    "block_on_incline", "angle_of_repose", "atwood", "table_and_hanging", "incline_and_hanging",
    "two_blocks_opposing_forces", "lift", "kinematics", "two_strings", "lami",
]
