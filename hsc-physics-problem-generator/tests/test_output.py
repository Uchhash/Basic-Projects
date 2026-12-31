import json

import pytest

from physgen import generate, to_html, to_json, to_markdown, to_text, topic_names
from physgen.cli import main
from physgen.core import fmt


def test_same_seed_same_problems():
    a = [p.question["en"] for p in generate("mixed", 10, 2, seed=123)]
    b = [p.question["en"] for p in generate("mixed", 10, 2, seed=123)]
    c = [p.question["en"] for p in generate("mixed", 10, 2, seed=124)]
    assert a == b and a != c


@pytest.mark.parametrize("lang", ["en", "bn"])
def test_every_problem_is_complete_in_both_languages(lang):
    for key in topic_names():
        for d in (1, 2, 3):
            for s in range(10):
                p = generate(key, 1, d, s)[0]
                assert p.question[lang].strip() and p.title[lang].strip()
                assert p.steps and all(st[lang].strip() for st in p.steps)
                assert p.answers and all(a.name[lang] for a in p.answers)
                assert "{" not in p.question[lang] and "nan" not in p.question[lang]


def test_bengali_questions_are_in_bengali():
    for key in topic_names():
        q = generate(key, 1, 2, 0)[0].question["bn"]
        assert any("\u0980" <= ch <= "\u09ff" for ch in q), key


def test_renderers():
    probs = generate("mixed", 6, 3, seed=9)
    for lang in ("en", "bn"):
        assert "Problem 1" in to_text(probs) or lang == "bn"
        md = to_markdown(probs, lang)
        assert md.count("<details>") == 6
        page = to_html(probs, lang, seed=9)
        assert page.startswith("<!DOCTYPE html>") and page.count('class="q"') == 6
    data = json.loads(to_json(probs))
    assert len(data) == 6 and data[0]["answers"]


def test_check_tolerance():
    p = generate("connected", 1, 1, seed=1)[0]
    a = p.answers[0]
    assert p.check(a.symbol, a.value * 1.01)
    assert not p.check(a.symbol, a.value * 1.05)


def test_fmt():
    assert fmt(25.61234) == "25.6"
    assert fmt(3.0) == "3"
    assert fmt(6.9e6) == "6.9 × 10⁶"
    assert fmt(0.0451) == "0.0451"
    assert fmt(17.9734) == "18.0"    # significant zero kept
    assert fmt(2.5) == "2.5" and fmt(36.75) == "36.75"   # exact givens shown as they are


def test_cli(tmp_path, capsys):
    assert main(["list"]) == 0
    out = tmp_path / "w.html"
    assert main(["generate", "-n", "4", "-s", "5", "-f", "html", "-o", str(out)]) == 0
    assert out.read_text(encoding="utf-8").count('class="q"') == 4
    assert main(["generate", "-t", "nope"]) == 2


def test_quiz_marks_answers(monkeypatch, capsys):
    p = generate("connected", 1, 1, seed=1)[0]
    replies = iter([str(a.value) for a in p.answers])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(replies))
    main(["quiz", "-t", "connected", "-d", "1", "-n", "1", "-s", "1"])
    assert f"Score: {len(p.answers)}/{len(p.answers)}" in capsys.readouterr().out
