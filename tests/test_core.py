import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from sishanchuang.core import render, WINDOWS


def test_four_windows_one_wall():
    r = render({w: f"内容-{w}" for w in WINDOWS})
    assert r["complete"] and set(r["wall"]) == set(WINDOWS)


def test_missing_window_reported():
    r = render({"philosophy": "道"})
    assert not r["complete"] and r["missing"] == ["theory", "code", "achievement"]
