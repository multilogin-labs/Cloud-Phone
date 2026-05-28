from core.human_driver import HumanDriver


def test_feed_scroll_anchors_respect_viewport():
    human = HumanDriver(seed=9)
    (sx, sy), (ex, ey) = human.feed_scroll_anchors((1080, 1920), direction="down")
    assert 0 < sx < 1080
    assert 0 < ex < 1080
    assert sy > ey
