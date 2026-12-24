import sys
sys.path.insert(0, "src")
from matcher.data_gen import generate

def test_seed_42_is_identical():
    c1, j1, o1 = generate(seed=42)
    c2, j2, o2 = generate(seed=42)
    assert c1 == c2 and j1 == j2 and o1 == o2

def test_counts():
    c, j, o = generate(seed=42)
    assert len(c) == 300
    assert len(j) == 60
    assert len(o) == 1200