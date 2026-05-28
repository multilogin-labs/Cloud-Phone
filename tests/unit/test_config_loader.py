from core.config_loader import deep_merge


def test_deep_merge_preserves_nested_keys():
    base = {"a": {"x": 1, "y": 2}, "b": 3}
    overlay = {"a": {"y": 9}, "c": 5}
    merged = deep_merge(base, overlay)
    assert merged["a"]["x"] == 1
    assert merged["a"]["y"] == 9
    assert merged["b"] == 3
    assert merged["c"] == 5
