"""Run ``python -m newtonlab`` to see a tour of worked examples."""
from . import (atwood, block_on_incline, resultant, two_blocks_opposing_forces, two_strings,
               table_and_hanging, angle_of_repose, kinematics)

EXAMPLES = [
    lambda: resultant(3, 4, 90),
    lambda: two_blocks_opposing_forces(5, 50, 30, 3, 30, 60),
    lambda: block_on_incline(2, 30, mu_s=0.4, mu_k=0.3),
    lambda: angle_of_repose(0.4),
    lambda: atwood(5, 3),
    lambda: table_and_hanging(4, 2, mu_s=0.3, mu_k=0.25),
    lambda: two_strings(100, 30, 60),
    lambda: kinematics(u=0, a=9.8, s=20),
]


def main() -> None:
    for make in EXAMPLES:
        print(make())
        print()


if __name__ == "__main__":
    main()
