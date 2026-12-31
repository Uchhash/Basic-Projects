import pytest

pytest.importorskip("matplotlib")
import matplotlib
matplotlib.use("Agg")

from newtonlab import Vector
from newtonlab.plotting import acceleration_vs_angle, free_body_incline, vector_addition


def test_plots_draw_without_error(tmp_path):
    for i, ax in enumerate([
        vector_addition(Vector(3, 1), Vector(1, 3)),
        free_body_incline(2, 30, mu_s=0.4, mu_k=0.3),
        free_body_incline(2, 30, mu_s=0.2, push=30, push_angle=10),
        acceleration_vs_angle(0.5, 0.4),
    ]):
        path = tmp_path / f"p{i}.png"
        ax.figure.savefig(path)
        assert path.stat().st_size > 1000
