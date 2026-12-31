"""Five exam-style problems solved with newtonlab. Run:  python examples/worked_examples.py"""
from newtonlab import (Vector, atwood, block_on_incline, incline_and_hanging, two_blocks_opposing_forces,
                       work_done)

problems = {
    "1. Two blocks pulled in opposite directions (frictionless)":
        two_blocks_opposing_forces(m1=5, F1=50, angle1=30, m2=3, F2=30, angle2=60),
    "2. Will a 4 kg box slide down a 25° ramp with μs = 0.5?":
        block_on_incline(4, 25, mu_s=0.5, mu_k=0.4),
    "3. Pushing a 10 kg crate up a 20° ramp with 80 N along the ramp, μ = 0.2":
        block_on_incline(10, 20, mu_s=0.2, push=80),
    "4. A 6 kg block on a 30° slope tied to a hanging 4 kg mass, μ = 0.1":
        incline_and_hanging(6, 30, 4, mu_s=0.1),
    "5. Work done by F = (5, 2) N moving a body through s = (3, -1) m":
        work_done(Vector(5, 2), Vector(3, -1)),
    "Bonus: Atwood machine, 2.5 kg and 1.5 kg": atwood(2.5, 1.5),
}

for heading, sol in problems.items():
    print(heading)
    print(sol)
    print()
