from core.human_driver import HumanDriver


def test_feed_scroll_anchors_respect_viewport():
    human = HumanDriver(seed=9)
    (sx, sy), (ex, ey) = human.feed_scroll_anchors((1080, 1920), direction="down")
    assert 0 < sx < 1080
    assert 0 < ex < 1080
    assert sy > ey


def test_profile_bounds_apply_to_typing_and_scroll():
    human = HumanDriver(
        seed=2,
        typing_min_interval=0.05,
        typing_max_interval=0.08,
        scroll_min_duration_ms=1200,
        scroll_max_duration_ms=1400,
    )
    interval = human.typing_interval("hello world")
    duration = human.scroll_duration_ms()
    assert 0.05 <= interval <= 0.08
    assert 1200 <= duration <= 1400
