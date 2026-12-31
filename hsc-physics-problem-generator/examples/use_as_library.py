"""Use physgen from your own Python code, for example to make a class set with one seed per student."""
from physgen import generate, to_html

# One problem of each level on projectiles
for level in (1, 2, 3):
    p = generate("projectile", n=1, difficulty=level, seed=42)[0]
    print(f"Level {level}: {p.question['en']}")
    print("   answers:", "; ".join(a.text() for a in p.answers))

# A different (but equally hard) worksheet for each student, reproducible from the seed
for roll in (101, 102, 103):
    problems = generate("mixed", n=6, difficulty=2, seed=roll)
    with open(f"worksheet_{roll}.html", "w", encoding="utf-8") as fh:
        fh.write(to_html(problems, lang="bn", seed=roll))
    print("wrote", f"worksheet_{roll}.html")

# Mark a student's answer (2% tolerance by default)
p = generate("connected", n=1, difficulty=1, seed=5)[0]
print(p.question["en"])
print("Is a = 3.3 right?", p.check("a", 3.3))
